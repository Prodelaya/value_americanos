# Diseño de Base de Datos - Value Betting System

> **Motor:** PostgreSQL  
> **Principio:** Separar **hot path** (detección de valor) del **cold path** (histórico/análisis)

---

## Arquitectura de Datos

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           HOT PATH (Tiempo Real)                        │
│                   Latencia crítica - Tablas mínimas                     │
├─────────────────────────────────────────────────────────────────────────┤
│  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐                  │
│  │   sports    │    │   fixtures  │    │  odds_live  │ ← Snapshot actual│
│  └─────────────┘    └─────────────┘    └─────────────┘                  │
│         │                  │                  │                         │
│         └──────────────────┼──────────────────┘                         │
│                            ▼                                            │
│                   ┌─────────────────┐                                   │
│                   │  value_alerts   │ ← Alertas detectadas (sin dupes)  │
│                   └─────────────────┘                                   │
└─────────────────────────────────────────────────────────────────────────┘
                                │
                                │ (async, no bloquea)
                                ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                          COLD PATH (Análisis)                           │
│                   Background jobs - Sin impacto en latencia             │
├─────────────────────────────────────────────────────────────────────────┤
│  ┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐      │
│  │  odds_history   │    │  bet_results    │    │  daily_stats    │      │
│  │  (particionada) │    │                 │    │                 │      │
│  └─────────────────┘    └─────────────────┘    └─────────────────┘      │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## Principios de Diseño

| Principio | Implementación |
|-----------|----------------|
| **Latencia mínima** | Hot path con ≤5 tablas, índices optimizados |
| **Histórico sin impacto** | Escritura async a `odds_history` via queue/background |
| **Extensible** | `sports`, `bookmakers`, `market_types` como tablas lookup |
| **Particionamiento** | `odds_history` particionada por mes para queries rápidas |
| **Deduplicación** | Redis para hot path, BD solo guarda alertas únicas |

---

## HOT PATH - Tablas Críticas

### 1. `sports`

Catálogo de deportes soportados.

```sql
CREATE TABLE sports (
    id SMALLINT PRIMARY KEY,  -- Mismo ID que RapidAPI
    name VARCHAR(50) NOT NULL,
    slug VARCHAR(30) NOT NULL UNIQUE,
    is_active BOOLEAN DEFAULT true,
    
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Datos iniciales
INSERT INTO sports (id, name, slug) VALUES
    (18, 'Basketball', 'basketball'),
    (12, 'American Football', 'american-football'),
    (10, 'Soccer', 'soccer');
```

---

### 2. `bookmakers`

Catálogo de casas de apuestas (sharps y softs).

```sql
CREATE TABLE bookmakers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    slug VARCHAR(50) NOT NULL UNIQUE,  -- Slug de RapidAPI
    
    -- Clasificación
    is_sharp BOOLEAN DEFAULT false,
    is_soft BOOLEAN DEFAULT false,
    
    -- Fuente de datos
    source VARCHAR(20) NOT NULL,  -- 'odds-api-io', 'pinbook', 'scraping', 'both'
    
    -- Metadata
    has_live_odds BOOLEAN DEFAULT false,
    clone_of VARCHAR(50),  -- Si es clon de otra casa
    
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Índice para búsqueda rápida
CREATE INDEX idx_bookmakers_slug ON bookmakers(slug);
CREATE INDEX idx_bookmakers_sharp ON bookmakers(is_sharp) WHERE is_sharp = true;
CREATE INDEX idx_bookmakers_soft ON bookmakers(is_soft) WHERE is_soft = true;

-- Datos iniciales
-- Fuentes: 'odds-api-io' (Odds-API.io), 'pinbook' (PinBook), 'scraping' (Versus scraper)
INSERT INTO bookmakers (name, slug, is_sharp, is_soft, source) VALUES
    -- Sharps
    ('Pinnacle Sports', 'pinnacle', true, false, 'pinbook'),
    ('Circa Sports', 'Circa', true, false, 'odds-api-io'),
    -- Softs americanas (Odds-API.io)
    ('FanDuel', 'FanDuel', false, true, 'odds-api-io'),
    ('DraftKings', 'DraftKings', false, true, 'odds-api-io'),
    ('Bet365', 'Bet365', false, true, 'odds-api-io'),
    -- Softs españolas (Odds-API.io)
    ('Betfair ES', 'Betfair ES', false, true, 'odds-api-io'),
    ('Luckia ES', 'Luckia ES', false, true, 'odds-api-io'),
    ('Bwin ES', 'Bwin ES', false, true, 'odds-api-io'),
    ('LeoVegas ES', 'LeoVegas ES', false, true, 'odds-api-io'),
    ('PAF ES', 'PAF ES', false, true, 'odds-api-io'),
    -- Scraping
    ('Versus', 'versus', false, true, 'scraping');
```

---

### 3. `competitions`

Torneos/Ligas por deporte.

```sql
CREATE TABLE competitions (
    id INTEGER PRIMARY KEY,  -- ID de RapidAPI o generado
    sport_id SMALLINT NOT NULL REFERENCES sports(id),
    
    name VARCHAR(100) NOT NULL,
    country VARCHAR(50),
    
    -- IDs externos para mapeo
    rapidapi_tournament_id INTEGER,
    versus_competition_id VARCHAR(20),
    
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_competitions_sport ON competitions(sport_id);
CREATE INDEX idx_competitions_versus ON competitions(versus_competition_id);

-- Datos iniciales
INSERT INTO competitions (id, sport_id, name, country, versus_competition_id) VALUES
    (1, 18, 'NBA', 'USA', '465579');
```

---

### 4. `fixtures`

Partidos/Eventos. Tabla central del sistema.

```sql
CREATE TABLE fixtures (
    id BIGSERIAL PRIMARY KEY,
    
    -- Identificadores externos
    rapidapi_fixture_id VARCHAR(50),  -- "id1000001156418589"
    versus_event_id VARCHAR(20),       -- "25919559"
    
    -- Relaciones
    competition_id INTEGER REFERENCES competitions(id),
    sport_id SMALLINT NOT NULL REFERENCES sports(id),
    
    -- Equipos
    home_team VARCHAR(100) NOT NULL,
    away_team VARCHAR(100) NOT NULL,
    
    -- Tiempo
    start_time TIMESTAMPTZ NOT NULL,
    status VARCHAR(20) DEFAULT 'upcoming',  -- upcoming, live, finished
    
    -- Scores (para settlement)
    home_score SMALLINT,
    away_score SMALLINT,
    
    -- Timestamps
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

-- Índices críticos para hot path
CREATE UNIQUE INDEX idx_fixtures_versus ON fixtures(versus_event_id) WHERE versus_event_id IS NOT NULL;
CREATE UNIQUE INDEX idx_fixtures_rapidapi ON fixtures(rapidapi_fixture_id) WHERE rapidapi_fixture_id IS NOT NULL;
CREATE INDEX idx_fixtures_status_time ON fixtures(status, start_time) WHERE status = 'upcoming';
CREATE INDEX idx_fixtures_sport_status ON fixtures(sport_id, status);
```

---

### 5. `market_types`

Tipos de mercado (Moneyline, Spread, Total, etc).

```sql
CREATE TABLE market_types (
    id SMALLINT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    slug VARCHAR(30) NOT NULL UNIQUE,
    
    -- Características
    has_line BOOLEAN DEFAULT false,  -- Spread/Total tienen línea, ML no
    
    is_active BOOLEAN DEFAULT true
);

INSERT INTO market_types (id, name, slug, has_line) VALUES
    (1, 'Moneyline', 'moneyline', false),
    (2, 'Spread', 'spread', true),
    (3, 'Total', 'total', true);
```

---

### 5b. `selection_opposites`

Mapeo de selecciones contrarias para detección de valor.

> **Lógica de Valor:** Comparamos cuota SHARP de lado A vs cuota SOFT de lado B (contrario).
> Si hay arbitraje >= -1%, apostamos en SOFT lado B.

```sql
CREATE TABLE selection_opposites (
    selection VARCHAR(20) PRIMARY KEY,
    opposite VARCHAR(20) NOT NULL
);

-- Mapeo de contrarios
INSERT INTO selection_opposites (selection, opposite) VALUES
    ('home', 'away'),
    ('away', 'home'),
    ('over', 'under'),
    ('under', 'over');
```

**Ejemplo de uso:**
```
Sharp (Circa):  Under 220.5 @ 2.05  ← selection='under'
Soft (Versus):  Over  220.5 @ 1.99  ← opposite='over'

Arb% = (1 - 1/2.05 - 1/1.99) × 100 
     = (1 - 0.4878 - 0.5025) × 100 
     = +0.97%

Si >= -1% → ALERTA: Apostar Versus Over 220.5 @ 1.99
```

---

### 6. `odds_live` ⚡

**Tabla crítica para latencia.** Solo último snapshot de cuotas.

```sql
CREATE TABLE odds_live (
    id BIGSERIAL PRIMARY KEY,
    
    fixture_id BIGINT NOT NULL REFERENCES fixtures(id) ON DELETE CASCADE,
    bookmaker_id INTEGER NOT NULL REFERENCES bookmakers(id),
    market_type_id SMALLINT NOT NULL REFERENCES market_types(id),
    
    -- Selección
    selection VARCHAR(20) NOT NULL,  -- 'home', 'away', 'over', 'under'
    
    -- Valores
    line DECIMAL(6,2),  -- NULL para moneyline
    price DECIMAL(6,3) NOT NULL,  -- Cuota decimal (ej: 1.95)
    
    -- Estado
    is_suspended BOOLEAN DEFAULT false,
    
    -- Timestamp de última actualización
    updated_at TIMESTAMPTZ DEFAULT NOW(),
    
    -- Constraint de unicidad para upsert
    CONSTRAINT uq_odds_live UNIQUE (fixture_id, bookmaker_id, market_type_id, selection)
);

-- Índices para consultas de valor
CREATE INDEX idx_odds_live_fixture ON odds_live(fixture_id);
CREATE INDEX idx_odds_live_lookup ON odds_live(fixture_id, market_type_id, selection);
```

---

### 7. `value_alerts` 🎯

Alertas de valor detectadas (solo las que pasan deduplicación).

> **Importante:** El `pick_selection` es el lado que apostamos en SOFT (Versus).
> El `sharp_selection` es el lado CONTRARIO usado como referencia.

```sql
CREATE TABLE value_alerts (
    id BIGSERIAL PRIMARY KEY,
    
    fixture_id BIGINT NOT NULL REFERENCES fixtures(id),
    market_type_id SMALLINT NOT NULL REFERENCES market_types(id),
    
    -- ========== PICK (lo que apostamos en SOFT) ==========
    pick_selection VARCHAR(20) NOT NULL,  -- 'home', 'away', 'over', 'under'
    pick_line DECIMAL(6,2),               -- Línea del pick (ej: 120.5)
    pick_price DECIMAL(6,3) NOT NULL,     -- Cuota a la que apostamos
    pick_bookmaker_id INTEGER NOT NULL REFERENCES bookmakers(id),  -- Versus
    
    -- ========== SHARP REFERENCE (lado contrario) ==========
    sharp_selection VARCHAR(20) NOT NULL, -- Lado contrario usado como referencia
    sharp_line DECIMAL(6,2),              -- Línea de referencia sharp
    sharp_price DECIMAL(6,3) NOT NULL,    -- Cuota sharp del contrario
    sharp_bookmaker_id INTEGER NOT NULL REFERENCES bookmakers(id),  -- Circa/Pinnacle
    
    -- ========== MÉTRICAS DE VALOR ==========
    arb_percent DECIMAL(6,3) NOT NULL,    -- Ej: -0.5, 2.3, 5.1
    value_tier VARCHAR(10) NOT NULL,      -- 'red', 'orange', 'yellow', 'green'
    
    -- ========== CONTEXTO ==========
    home_team VARCHAR(100),               -- Para mensaje de alerta
    away_team VARCHAR(100),               -- Para mensaje de alerta
    time_to_start INTERVAL,               -- Tiempo restante al partido
    
    -- ========== ESTADO ==========
    was_sent BOOLEAN DEFAULT true,        -- Si pasó deduplicación y se envió
    sent_at TIMESTAMPTZ DEFAULT NOW(),
    
    -- ========== TRACKING RESULTADOS ==========
    assumed_stake DECIMAL(10,2),          -- Stake asumido según tier
    
    created_at TIMESTAMPTZ DEFAULT NOW(),
    
    -- Constraint: pick y sharp deben ser contrarios
    CONSTRAINT chk_opposite_selections CHECK (
        (pick_selection = 'home' AND sharp_selection = 'away') OR
        (pick_selection = 'away' AND sharp_selection = 'home') OR
        (pick_selection = 'over' AND sharp_selection = 'under') OR
        (pick_selection = 'under' AND sharp_selection = 'over')
    )
);

-- Índices para análisis
CREATE INDEX idx_alerts_fixture ON value_alerts(fixture_id);
CREATE INDEX idx_alerts_date ON value_alerts(created_at);
CREATE INDEX idx_alerts_tier ON value_alerts(value_tier);
```

---

## COLD PATH - Tablas de Análisis

### 8. `odds_history` (Particionada)

Histórico de cambios de cuotas. **Escritura async, no bloquea hot path.**

```sql
CREATE TABLE odds_history (
    id BIGSERIAL,
    
    fixture_id BIGINT NOT NULL,
    bookmaker_id INTEGER NOT NULL,
    market_type_id SMALLINT NOT NULL,
    selection VARCHAR(20) NOT NULL,
    
    line DECIMAL(6,2),
    price DECIMAL(6,3) NOT NULL,
    
    captured_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    
    PRIMARY KEY (id, captured_at)  -- Necesario para particionamiento
) PARTITION BY RANGE (captured_at);

-- Crear particiones por mes
CREATE TABLE odds_history_2026_01 PARTITION OF odds_history
    FOR VALUES FROM ('2026-01-01') TO ('2026-02-01');
CREATE TABLE odds_history_2026_02 PARTITION OF odds_history
    FOR VALUES FROM ('2026-02-01') TO ('2026-03-01');
-- ... (crear automáticamente con cron job)

-- Índice para consultas de CLV
CREATE INDEX idx_history_fixture_book ON odds_history(fixture_id, bookmaker_id, captured_at DESC);
```

**Script para crear particiones automáticamente:**

```sql
-- Ejecutar mensualmente via pg_cron o script externo
CREATE OR REPLACE FUNCTION create_odds_history_partition()
RETURNS void AS $$
DECLARE
    partition_date DATE := DATE_TRUNC('month', NOW() + INTERVAL '1 month');
    partition_name TEXT := 'odds_history_' || TO_CHAR(partition_date, 'YYYY_MM');
    start_date TEXT := TO_CHAR(partition_date, 'YYYY-MM-DD');
    end_date TEXT := TO_CHAR(partition_date + INTERVAL '1 month', 'YYYY-MM-DD');
BEGIN
    EXECUTE format(
        'CREATE TABLE IF NOT EXISTS %I PARTITION OF odds_history FOR VALUES FROM (%L) TO (%L)',
        partition_name, start_date, end_date
    );
END;
$$ LANGUAGE plpgsql;
```

---

### 9. `bet_results`

Resultados de las apuestas (basado en alertas enviadas).

```sql
CREATE TABLE bet_results (
    id BIGSERIAL PRIMARY KEY,
    
    value_alert_id BIGINT NOT NULL REFERENCES value_alerts(id),
    fixture_id BIGINT NOT NULL REFERENCES fixtures(id),
    
    -- Datos de la apuesta
    stake DECIMAL(10,2) NOT NULL,
    odds_at_bet DECIMAL(6,3) NOT NULL,
    
    -- Resultado
    result VARCHAR(10),  -- 'won', 'lost', 'push', 'void'
    profit DECIMAL(10,2),  -- stake * (odds - 1) o -stake
    
    -- Settlement
    settled_at TIMESTAMPTZ,
    settled_by VARCHAR(20),  -- 'auto', 'manual'
    
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX idx_results_alert ON bet_results(value_alert_id);
CREATE INDEX idx_results_fixture ON bet_results(fixture_id);
```

---

### 10. `daily_stats`

Estadísticas agregadas por día (para dashboards).

```sql
CREATE TABLE daily_stats (
    id SERIAL PRIMARY KEY,
    
    stat_date DATE NOT NULL,
    sport_id SMALLINT REFERENCES sports(id),
    
    -- Conteos
    fixtures_tracked INTEGER DEFAULT 0,
    alerts_detected INTEGER DEFAULT 0,
    alerts_sent INTEGER DEFAULT 0,
    
    -- Resultados
    bets_won INTEGER DEFAULT 0,
    bets_lost INTEGER DEFAULT 0,
    bets_push INTEGER DEFAULT 0,
    
    -- Financiero
    total_stake DECIMAL(12,2) DEFAULT 0,
    total_profit DECIMAL(12,2) DEFAULT 0,
    roi_percent DECIMAL(6,3),
    
    -- Promedios
    avg_arb_percent DECIMAL(6,3),
    avg_clv DECIMAL(6,3),
    
    CONSTRAINT uq_daily_stats UNIQUE (stat_date, sport_id)
);

CREATE INDEX idx_daily_stats_date ON daily_stats(stat_date DESC);
```

---

## Flujo de Datos

```
┌─────────────────────────────────────────────────────────────────────────┐
│  VERSUS SCRAPER                                                         │
│  (cada 1-2 seg)                                                         │
└───────────────────────────────────┬─────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  1. UPSERT odds_live (soft)                                             │
│     INSERT ... ON CONFLICT (fixture_id, bookmaker_id, ...) DO UPDATE    │
└───────────────────────────────────┬─────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  RAPIDAPI CLIENT                                                        │
│  (polling según budget)                                                 │
└───────────────────────────────────┬─────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  2. UPSERT odds_live (sharps)                                           │
│  3. ASYNC: INSERT odds_history (background queue)                       │
└───────────────────────────────────┬─────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│  VALUE DETECTOR                                                         │
│  SELECT soft.price, sharp.price FROM odds_live ...                      │
│  Calcular Arb%                                                          │
└───────────────────────────────────┬─────────────────────────────────────┘
                                    │
                          Arb% >= -1%?
                                    │
                    ┌───────────────┴───────────────┐
                   NO                              SÍ
                    │                               │
                    ▼                               ▼
               [Ignorar]              ┌─────────────────────────────┐
                                      │ 4. Redis CHECK deduplicación│
                                      │    (TTL: tiempo_a_partido)  │
                                      └──────────────┬──────────────┘
                                                     │
                                           ¿Es nuevo?
                                                     │
                                      ┌──────────────┴──────────────┐
                                     NO                            SÍ
                                      │                             │
                                      ▼                             ▼
                                [Ignorar]          ┌─────────────────────────────┐
                                                   │ 5. INSERT value_alerts      │
                                                   │ 6. SET Redis key             │
                                                   │ 7. SEND Telegram             │
                                                   └─────────────────────────────┘
```

---

## Queries Críticas (Hot Path)

### Obtener cuotas actuales para comparación

```sql
-- Optimizado: usa índice idx_odds_live_lookup
SELECT 
    ol.selection,
    ol.line,
    ol.price,
    b.slug as bookmaker,
    b.is_sharp,
    b.is_soft
FROM odds_live ol
JOIN bookmakers b ON b.id = ol.bookmaker_id
WHERE ol.fixture_id = $1
  AND ol.market_type_id = $2
  AND ol.is_suspended = false;
```

### Query de Detección de Valor (Lados Contrarios) ⭐

```sql
-- Encuentra valor comparando SHARP lado A vs SOFT lado B (contrario)
-- Ejemplo: Sharp Under @ 2.05 vs Soft Over @ 1.99

SELECT 
    f.id as fixture_id,
    f.home_team,
    f.away_team,
    f.start_time,
    
    -- Pick (apostar en soft)
    soft.selection as pick_selection,
    soft.line as pick_line,
    soft.price as pick_price,
    soft_bk.id as pick_bookmaker_id,
    soft_bk.slug as pick_bookmaker,
    
    -- Sharp reference (lado contrario)
    sharp.selection as sharp_selection,
    sharp.line as sharp_line,
    sharp.price as sharp_price,
    sharp_bk.id as sharp_bookmaker_id,
    sharp_bk.slug as sharp_bookmaker,
    
    -- Cálculo de valor
    (1 - (1.0 / sharp.price) - (1.0 / soft.price)) * 100 as arb_percent
    
FROM odds_live sharp
JOIN odds_live soft 
    ON sharp.fixture_id = soft.fixture_id
    AND sharp.market_type_id = soft.market_type_id
    AND sharp.line = soft.line  -- Misma línea
JOIN selection_opposites opp 
    ON sharp.selection = opp.selection 
    AND soft.selection = opp.opposite  -- Lados contrarios
JOIN bookmakers sharp_bk ON sharp.bookmaker_id = sharp_bk.id
JOIN bookmakers soft_bk ON soft.bookmaker_id = soft_bk.id
JOIN fixtures f ON sharp.fixture_id = f.id
WHERE sharp_bk.is_sharp = true
  AND soft_bk.is_soft = true
  AND sharp.is_suspended = false
  AND soft.is_suspended = false
  AND f.status = 'upcoming'
  AND (1 - (1.0 / sharp.price) - (1.0 / soft.price)) * 100 >= -1.0;  -- Umbral de valor
```

**Resultado ejemplo:**
```
fixture_id | home_team | away_team | pick_selection | pick_line | pick_price | sharp_selection | sharp_price | arb_percent
-----------+-----------+-----------+----------------+-----------+------------+-----------------+-------------+------------
123        | Lakers    | Celtics   | over           | 220.5     | 1.99       | under           | 2.05        | +0.97
```

### Upsert de cuotas (Versus → odds_live)

```sql
INSERT INTO odds_live (fixture_id, bookmaker_id, market_type_id, selection, line, price, updated_at)
VALUES ($1, $2, $3, $4, $5, $6, NOW())
ON CONFLICT (fixture_id, bookmaker_id, market_type_id, selection)
DO UPDATE SET 
    line = EXCLUDED.line,
    price = EXCLUDED.price,
    is_suspended = false,
    updated_at = NOW()
WHERE odds_live.price != EXCLUDED.price 
   OR odds_live.line IS DISTINCT FROM EXCLUDED.line;
```

---

## Mantenimiento y Limpieza

```sql
-- Limpiar odds_live de partidos terminados (diario)
DELETE FROM odds_live 
WHERE fixture_id IN (
    SELECT id FROM fixtures WHERE status = 'finished'
);

-- Limpiar particiones antiguas de odds_history (mensual)
DROP TABLE IF EXISTS odds_history_2025_01;  -- Datos de hace >1 año

-- Vacuum para recuperar espacio
VACUUM ANALYZE odds_live;
VACUUM ANALYZE value_alerts;
```

---

## Extensibilidad

### Añadir nuevo deporte

```sql
INSERT INTO sports (id, name, slug) VALUES (10, 'Soccer', 'soccer');
INSERT INTO competitions (id, sport_id, name, versus_competition_id) 
VALUES (100, 10, 'La Liga', '123456');
```

### Añadir nueva casa soft

```sql
INSERT INTO bookmakers (name, slug, is_soft, source) 
VALUES ('Sportium', 'sportium', true, 'scraping');
```

### Añadir nuevo tipo de mercado

```sql
INSERT INTO market_types (id, name, slug, has_line) 
VALUES (10, 'Player Points', 'player-points', true);
```

---

## Resumen de Tablas

| Tabla | Path | Propósito | Rows estimadas |
|-------|------|-----------|----------------|
| `sports` | Hot | Catálogo deportes | ~10 |
| `bookmakers` | Hot | Catálogo casas | ~50 |
| `competitions` | Hot | Ligas/torneos | ~100 |
| `market_types` | Hot | Tipos de mercado | ~20 |
| `fixtures` | Hot | Partidos activos | ~1,000/mes |
| `odds_live` | **Hot** | Cuotas actuales | ~10,000 |
| `value_alerts` | Hot | Alertas enviadas | ~500/mes |
| `odds_history` | Cold | Histórico cuotas | ~1M+/mes |
| `bet_results` | Cold | Resultados apuestas | ~500/mes |
| `daily_stats` | Cold | Stats agregadas | ~30/mes |
