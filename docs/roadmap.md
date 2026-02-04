# Roadmap de Desarrollo - Value Betting System

> **Stack:** Python 3.11+ | PostgreSQL | Redis | Ubuntu Server  
> **Principio:** Arquitectura correcta desde el inicio, optimizada para mínima latencia y extensibilidad

---

## Visión General

```
FASE 0 → FASE 1 → FASE 2 ──┐
                           ├──→ FASE 4 → FASE 5 → FASE 6 → FASE 7 → FASE 8
FASE 0 → FASE 1 → FASE 3 ──┘
```

| Fase | Nombre | Dependencias |
|------|--------|--------------|
| 0 | Infraestructura Base | - |
| 1 | Capa de Datos | Fase 0 |
| 2 | Scraper Versus | Fase 1 |
| 3 | Cliente RapidAPI | Fase 1 |
| 4 | Motor de Detección | Fases 2, 3 |
| 5 | Deduplicación + Alertas | Fase 4 |
| 6 | Orquestación | Fase 5 |
| 7 | Observabilidad + Testing | Fase 6 |
| 8 | Despliegue | Fase 7 |

---

## Stack Tecnológico Recomendado

| Componente | Tecnología | Justificación |
|------------|------------|---------------|
| Runtime | Python 3.11+ | Mejoras de performance, mejor typing |
| Event Loop | uvloop | 2-4x más rápido que asyncio default |
| HTTP Client | httpx | Async nativo, HTTP/2, connection pooling |
| PostgreSQL Driver | asyncpg | Driver nativo async, el más rápido para PostgreSQL |
| Redis Client | redis-py (async) | Cliente oficial con soporte async completo |
| Scraping | playwright-async | Headless browser, capacidades anti-detection |
| Validation | Pydantic v2 | Validación rápida (core implementado en Rust) |
| JSON Parsing | orjson | 10x más rápido que json de la librería estándar |
| Config | pydantic-settings | Configuración type-safe desde variables de entorno |
| Logging | structlog | Logging estructurado, async-friendly |
| Telegram | python-telegram-bot | Async, bien mantenido, API completa |

---

## FASE 0: Infraestructura Base

> **Objetivo:** Proyecto configurado, dependencias instaladas, servicios funcionando

### Tareas

#### 0.1 Inicialización del Proyecto

**Subtareas:**
- Crear estructura de carpetas del proyecto
- Configurar gestor de dependencias (uv o poetry)
- Instalar dependencias core del stack

**Consideraciones:**
- Usar estructura de Clean Architecture para facilitar testing y extensibilidad
- Separar código de dominio (`core/`) de infraestructura (`infrastructure/`)

**Información para el equipo:**
- Ver sección "Stack Tecnológico Recomendado" para lista de dependencias
- Estructura de carpetas recomendada documentada abajo

---

#### 0.2 Configuración de Variables de Entorno

**Subtareas:**
- Crear archivo `.env.example` como template
- Implementar módulo de configuración centralizado

**Variables requeridas:**
| Variable | Descripción |
|----------|-------------|
| `DATABASE_URL` | Conexión PostgreSQL |
| `REDIS_URL` | Conexión Redis |
| `RAPIDAPI_KEY` | API key de RapidAPI (compartida) |
| `ODDS_API_IO_HOST` | Host Odds-API.io (odds-api1.p.rapidapi.com) |
| `PINBOOK_HOST` | Host PinBook (pinbook-odds.p.rapidapi.com) |
| `TELEGRAM_BOT_TOKEN` | Token del bot de Telegram |
| `TELEGRAM_CHAT_ID` | ID del chat para alertas |
| `VERSUS_POLLING_INTERVAL` | Intervalo de scraping Versus (segundos) |
| `ARB_THRESHOLD` | Umbral mínimo de Arb% (-1.0) |

**Consideraciones:**
- Usar Pydantic Settings para validación automática de configuración
- Fallar rápido si falta alguna variable crítica

---

#### 0.3 Docker Compose para Desarrollo

**Subtareas:**
- Crear docker-compose.yml con PostgreSQL y Redis
- Configurar volúmenes para persistencia de datos
- Verificar conectividad de servicios

**Consideraciones:**
- Usar versiones Alpine de las imágenes para menor tamaño
- PostgreSQL 16, Redis 7

---

#### 0.4 Logging Estructurado

**Subtareas:**
- Configurar structlog como logger principal
- Definir formato de logs (dev vs producción)

**Consideraciones:**
- En desarrollo: formato legible en consola
- En producción: formato JSON para parsing automático
- Incluir siempre: timestamp, level, mensaje, contexto

---

## FASE 1: Capa de Datos

> **Objetivo:** Base de datos operativa, modelos definidos, repositorios funcionando

### Tareas

#### 1.1 Migraciones de Base de Datos

**Subtareas:**
- Crear script de migración inicial con todas las tablas
- Implementar runner de migraciones

**Información para el equipo:**
- Esquema completo documentado en `docs/database-schema.md`
- Tablas Hot Path: `sports`, `bookmakers`, `competitions`, `fixtures`, `market_types`, `selection_opposites`, `odds_live`, `value_alerts`
- Tablas Cold Path: `odds_history` (particionada), `bet_results`, `daily_stats`

**Consideraciones:**
- `odds_history` debe ser particionada por mes desde el inicio
- Crear todos los índices documentados en el schema

---

#### 1.2 Modelos de Dominio

**Subtareas:**
- Definir entidades de negocio inmutables
- Implementar enums para tipos conocidos

**Entidades principales:**
| Entidad | Descripción |
|---------|-------------|
| `OddsSnapshot` | Cuota en un momento dado |
| `ValueAlert` | Oportunidad de valor detectada |
| `ValueTier` | Clasificación por Arb% (red/orange/yellow/green) |

**Consideraciones:**
- Usar dataclasses con `frozen=True` para inmutabilidad
- Usar `slots=True` para mejor uso de memoria
- Usar `Decimal` para todos los valores monetarios y cuotas

---

#### 1.3 Pool de Conexiones PostgreSQL

**Subtareas:**
- Implementar pool de conexiones async
- Implementar context manager para adquisición segura

**Consideraciones:**
- Pool size: min=5, max=20 (ajustar según carga)
- Usar asyncpg para máximo rendimiento
- Implementar reconnect automático

---

#### 1.4 Repositorios

**Subtareas:**
- Implementar `FixtureRepository`
- Implementar `OddsRepository`
- Implementar `ValueAlertRepository`

**Operaciones críticas por repositorio:**

**FixtureRepository:**
- Upsert desde Versus (by event_id)
- Upsert desde RapidAPI (by fixture_id)
- Vincular IDs Versus ↔ RapidAPI
- Obtener fixtures activos por deporte

**OddsRepository:**
- Upsert individual de cuota
- Bulk upsert para batch updates
- Obtener cuotas para comparación (soft + sharps por fixture)

**ValueAlertRepository:**
- Insertar alerta
- Obtener recientes (últimas 24h)
- Obtener por fixture

**Consideraciones:**
- Upserts con `ON CONFLICT DO UPDATE`
- Solo actualizar si el precio cambió (evitar writes innecesarios)

---

#### 1.5 Cliente Redis

**Subtareas:**
- Implementar cliente async
- Operaciones: exists, setex, delete

**Consideraciones:**
- Usar redis-py con modo async
- Pool de conexiones automático
- Manejo de reconexión

---

## FASE 2: Scraper Versus

> **Objetivo:** Extraer cuotas de Versus.es para NBA de forma confiable

### Tareas

#### 2.1 Scraper Base Abstracto

**Subtareas:**
- Crear clase base para scrapers
- Gestión de ciclo de vida (start/stop)
- Manejo de errores común

**Consideraciones:**
- Diseñar para extensibilidad (futuras casas de apuestas)
- Playwright async para máximo rendimiento

---

#### 2.2 Scraper Versus NBA

**Subtareas:**
- Navegar a URL de competición NBA
- Extraer lista de partidos con event_id
- Extraer mercados principales (Moneyline, Spread, Total)
- Parsear líneas y precios
- Detectar mercados suspendidos

**Información para el equipo:**
- URL NBA: `https://www.versus.es/apuestas/sports/basketball/competitions/465579/matches`
- Análisis DOM completo en `docs/scraping-plan.md`
- Selectores CSS clave documentados

**Selectores principales:**
| Elemento | Selector |
|----------|----------|
| Link del partido | `a.EventListItemDetails` |
| Botón de cuota | `div.ta-SelectionButtonView` |
| Línea/Hándicap | `div.ta-specification_text` |
| Precio (odds) | `div.ta-price_text` |

**Consideraciones:**
- Versus es SPA, requiere esperar renders JavaScript
- Orden de mercados en la página: Spread → Total → Moneyline
- Implementar reintentos con backoff exponencial

---

#### 2.3 Anti-Detection

**Subtareas:**
- Configurar User-Agent realista
- Configurar viewport y locale
- Añadir delays aleatorios

**Consideraciones:**
- User-Agent de Windows/Chrome actualizado
- Viewport: 1920x1080
- Locale: es-ES
- Delays: 1-3 segundos entre acciones críticas

---

#### 2.4 Tests del Scraper

**Subtareas:**
- Tests unitarios con HTML mockeado
- Smoke test con Versus real

---

## FASE 3: Clientes API (Odds-API.io + PinBook)

> **Objetivo:** Obtener cuotas sharps con rate limiting y caché usando estrategia dual de APIs

### Tareas

#### 3.1 Cliente HTTP Base

**Subtareas:**
- Implementar cliente HTTP async con rate limiting
- Semáforo para controlar concurrencia
- Logging de requests/responses

**Consideraciones:**
- **Odds-API.io:** 100 req/día (tier gratuito) - Circa, bookies españolas
- **PinBook:** 550 req/mes (~18/día) - Pinnacle detallado
- Usar httpx por mejor rendimiento que aiohttp
- Implementar circuit breaker para errores consecutivos

---

#### 3.2 Cliente RapidAPI Odds

**Subtareas:**
- Endpoint `/fixtures`: obtener fixture_id
- Endpoint `/odds`: obtener cuotas de sharps
- Parsear respuestas a modelos de dominio

**Información para el equipo:**
- Odds-API.io: `/v3/events`, `/v3/odds` - Circa, bookies españolas
- PinBook: `/kit/v1/markets`, `/kit/v1/sports` - Pinnacle
- Ver `docs/api-documentation/` para documentación completa
- Sport ID NBA: `basketball` (Odds-API.io) / `4` (PinBook)

**Consideraciones:**
- Solo pedir bookmakers necesarios (reduce tamaño respuesta)
- Cachear fixture_ids agresivamente

---

#### 3.3 Mapper de Equipos

**Subtareas:**
- Crear diccionario de aliases conocidos
- Implementar fuzzy matching como fallback
- Normalización de nombres (lowercase, sin puntuación)

**Consideraciones:**
- Nombres difieren entre Versus y RapidAPI
- Ejemplo: "LA Lakers" vs "Los Angeles Lakers"
- Guardar mappings nuevos para mejorar con el tiempo

---

#### 3.4 Caché de Fixtures

**Subtareas:**
- Cachear fixture_id en Redis
- Key format: `fixture:{sport}:{home}:{away}:{date}`
- TTL: 24 horas

**Consideraciones:**
- Fixtures no cambian, cachear agresivamente
- Reduce requests a API drásticamente

---

## FASE 4: Motor de Detección de Valor

> **Objetivo:** Comparar cuotas y detectar oportunidades de valor

### Tareas

#### 4.1 Calculadora de Arb%

**Subtareas:**
- Implementar fórmula de cálculo
- Implementar clasificación por tier

**Fórmula:**
```
Comparar: SHARP (lado A) vs SOFT (lado B contrario)
Ejemplo: Sharp Under @2.05 vs Soft Over @1.99

Arb% = (1 - 1/sharp_price - 1/soft_price) × 100
     = (1 - 1/2.05 - 1/1.99) × 100
     = (1 - 0.4878 - 0.5025) × 100
     = +0.97%
```

**Clasificación:**
| Tier | Rango Arb% | Color |
|------|------------|-------|
| RED | -1% a -0.5% | 🔴 |
| ORANGE | -0.5% a 1.5% | 🟠 |
| YELLOW | 1.5% a 4% | 🟡 |
| GREEN | > 4% | 🟢 |

**Consideraciones:**
- Usar `Decimal` para precisión
- Umbral mínimo configurable (-1% por defecto)

---

#### 4.2 Detector de Oportunidades

**Subtareas:**
- Implementar mapeo de lados contrarios
- Comparar cada sharp vs cada soft
- Filtrar por umbral Arb%

**Mapeo de contrarios:**
| Lado | Contrario |
|------|-----------|
| home | away |
| away | home |
| over | under |
| under | over |

**Consideraciones:**
- Solo comparar misma línea (ej: Under 220.5 vs Over 220.5)
- Verificar que mercados no estén suspendidos
- Retornar todas las oportunidades, ordenadas por Arb% descendente

---

## FASE 5: Deduplicación + Alertas

> **Objetivo:** Evitar spam y enviar alertas a Telegram

### Tareas

#### 5.1 Deduplicador Redis

**Subtareas:**
- Generar key única por oportunidad
- Verificar existencia antes de alertar
- Marcar como enviada con TTL

**Key format:**
```
alert:{fixture_id}:{market_type}:{selection}:{line}
```

**TTL strategy:**
- Basado en tiempo hasta inicio del partido
- Mínimo 30 minutos
- Máximo hasta 5 minutos después del inicio

**Consideraciones:**
- Si la cuota mejora significativamente, podría re-alertar (opcional)
- Limpiar keys huérfanas periódicamente

---

#### 5.2 Formateador de Mensajes

**Subtareas:**
- Diseñar formato de alerta Telegram
- Incluir toda la información relevante

**Formato propuesto:**
```
🟠 VALUE DETECTADO

🏀 Lakers vs Celtics
📊 Total

PICK: OVER 220.5 @ 1.99
📍 Versus

REF: Under @ 2.05 (Pinnacle)
Arb%: +0.97%
```

**Consideraciones:**
- Usar Markdown para formato
- Emoji según tier de valor
- Información clara y concisa

---

#### 5.3 Notificador Telegram

**Subtareas:**
- Implementar cliente async
- Método para enviar alerta formateada
- Manejo de errores de red

**Información para el equipo:**
- Token y Chat ID configurados en .env
- Usar parse_mode="Markdown"

**Consideraciones:**
- Rate limit de Telegram: 30 mensajes/segundo
- Reintentar en caso de error temporal
- Loggear cada mensaje enviado

---

## FASE 6: Orquestación

> **Objetivo:** Coordinar todos los componentes

### Tareas

#### 6.1 Event Bus Interno

**Subtareas:**
- Implementar pub/sub simple en memoria
- Eventos: odds_updated, value_detected, alert_sent

**Consideraciones:**
- Desacopla componentes
- Facilita testing
- No requiere infraestructura externa

---

#### 6.2 Polling Manager

**Subtareas:**
- Loop de scraping Versus (cada 2 segundos)
- Trigger fetch sharps cuando hay cambios
- Respetar rate limits de RapidAPI

**Estrategia de polling:**
| Origen | Frecuencia | Trigger |
|--------|------------|---------|
| Versus | Cada 2 seg | Continuo |
| RapidAPI | Bajo demanda | Cambio en Versus |

**Consideraciones:**
- Con tier gratuito (200 req/mes), ser muy selectivo con RapidAPI
- Priorizar partidos próximos a empezar
- Implementar budget de requests diario

---

#### 6.3 Flujo Principal

**Subtareas:**
- Inicialización ordenada de todos los servicios
- Loop principal con manejo de errores
- Shutdown graceful

**Flujo:**
1. Inicializar conexiones (DB, Redis)
2. Iniciar scraper Versus
3. Loop:
   - Scrape Versus
   - Detectar cambios
   - Si hay cambios y budget disponible → fetch sharps
   - Detectar valor
   - Deduplicar
   - Alertar
   - Sleep

**Consideraciones:**
- Capturar excepciones por fixture (no detener todo por un error)
- Logging detallado de cada paso
- Métricas de latencia de cada fase

---

## FASE 7: Observabilidad + Testing

> **Objetivo:** Monitoreo y cobertura de tests

### Tareas

#### 7.1 Métricas de Rendimiento

**Métricas a trackear:**
| Métrica | Descripción |
|---------|-------------|
| `scrape_duration_ms` | Tiempo de scraping Versus |
| `api_requests_total` | Requests a RapidAPI (total) |
| `api_requests_remaining` | Budget restante |
| `alerts_detected` | Alertas detectadas |
| `alerts_sent` | Alertas enviadas (post-dedup) |
| `latency_e2e_ms` | Tiempo total scrape → alert |

**Consideraciones:**
- Exponer métricas para dashboarding
- Alertar si latencia E2E supera umbral

---

#### 7.2 Health Checks

**Checks requeridos:**
- PostgreSQL: conexión activa
- Redis: conexión activa
- Versus scraper: último scrape exitoso < 30 seg
- RapidAPI: último request exitoso (si aplica)

---

#### 7.3 Tests

**Cobertura mínima:**
- Tests unitarios para `calculate_arb_percent`
- Tests unitarios para `Deduplicator`
- Tests unitarios para parsers de cuotas
- Tests de integración del flujo completo con mocks

---

## FASE 8: Despliegue

> **Objetivo:** Sistema corriendo en servidor de producción

### Tareas

#### 8.1 Containerización

**Subtareas:**
- Crear Dockerfile optimizado
- Instalar dependencias de Playwright (Chromium)
- Multi-stage build para imagen pequeña

**Consideraciones:**
- Imagen base: python:3.11-slim
- Instalar librerías de sistema para Chromium
- Copiar solo código necesario

---

#### 8.2 Docker Compose Producción

**Servicios:**
- App (value-betting)
- PostgreSQL (o servicio externo si ya existe)
- Redis (o servicio externo si ya existe)

**Consideraciones:**
- Volúmenes para persistencia
- Restart policy: always
- Límites de memoria si es necesario

---

#### 8.3 Alternativa: Systemd Service

**Subtareas:**
- Crear unit file para systemd
- Configurar auto-restart
- Configurar logging a journald

**Consideraciones:**
- Útil si no se quiere Docker
- Requiere venv en el servidor

---

#### 8.4 GitHub Actions CI/CD

**Workflows:**
1. **En Pull Request:** correr tests
2. **En push a main:** build y deploy automático

**Deploy flow:**
- Build imagen Docker
- Push a registry (o scp al servidor)
- SSH al servidor, pull, restart

---

#### 8.5 Monitoreo en Producción

**Subtareas:**
- Configurar logs persistentes
- Alertas si servicio se cae
- Dashboard de métricas básico

**Consideraciones:**
- Logs a archivo con rotación
- Health check endpoint para monitoreo externo
- Notificación a Telegram si hay errores críticos

---

## Estructura de Carpetas Recomendada

```
value_americanos/
├── src/
│   ├── main.py                    # Entry point
│   ├── config.py                  # Configuración
│   │
│   ├── core/                      # Lógica de negocio pura
│   │   ├── models.py              # Entidades de dominio
│   │   ├── value_detector.py      # Cálculo de Arb%
│   │   └── deduplicator.py        # Lógica deduplicación
│   │
│   ├── infrastructure/            # Adaptadores externos
│   │   ├── database/              # PostgreSQL
│   │   ├── redis/                 # Redis
│   │   ├── scrapers/              # Playwright scrapers
│   │   ├── api_clients/           # RapidAPI client
│   │   └── notifications/         # Telegram
│   │
│   ├── orchestration/             # Coordinación
│   │   ├── scheduler.py
│   │   ├── polling_manager.py
│   │   └── event_bus.py
│   │
│   └── observability/             # Monitoreo
│       ├── metrics.py
│       └── health.py
│
├── tests/
├── scripts/
├── docs/                          # Documentación del proyecto
│   ├── roadmap.md                 # Este documento
│   ├── database-schema.md         # Esquema de BD
│   ├── scraping-plan.md           # Plan de scraping
│   ├── api-documentation.md       # Documentación RapidAPI
│   ├── guia-endpoints-proyecto.md # Endpoints relevantes
│   ├── limites-api-polling.md     # Rate limits
│   ├── reporte_estrategia_sharps.md # Estrategia sharps
│   └── bookmakers-disponibles.md  # Lista de bookmakers
├── .env.example
├── pyproject.toml
├── Dockerfile
└── docker-compose.yml
```

---

## Consideraciones para Tier Gratuito

> [!CAUTION]
> Con ~118 requests/día combinados, el desarrollo debe ser estratégico.

**Límites Free Tier:**
| API | Límite | Uso recomendado |
|-----|--------|----------------|
| Odds-API.io | 100 req/día | Circa, bookies españolas |
| PinBook | 550 req/mes (~18/día) | Pinnacle (reservar para validación) |

### Estrategia por Fase

| Fase | Estrategia con APIs |
|------|---------------------|
| 0-2 | No se necesitan APIs |
| 3 | Implementar con mocks, 5-10 requests reales para validar |
| 4-6 | Usar datos cacheados de pruebas |
| 7 | Reservar 20-30 requests para tests E2E |

### Producción

- Considerar upgrade a Odds-API.io Pro ($49/mes) o PinBook Pro ($10/mes)
- Sin upgrade: sistema funcionará pero con detección limitada

---

## Documentación de Referencia

| Documento | Contenido |
|-----------|-----------|
| [database-schema.md](database-schema.md) | Esquema completo de BD |
| [scraping-plan.md](scraping-plan.md) | Análisis DOM Versus, selectores |
| [api-documentation.md](api-documentation.md) | Documentación RapidAPI |
| [guia-endpoints-proyecto.md](guia-endpoints-proyecto.md) | Endpoints relevantes |
| [limites-api-polling.md](limites-api-polling.md) | Rate limits y estrategia |
| [reporte_estrategia_sharps.md](reporte_estrategia_sharps.md) | Decisiones sobre sharps |
| [bookmakers-disponibles.md](bookmakers-disponibles.md) | Lista de bookmakers disponibles |
