# Guía de Endpoints para el Proyecto Value Betting NFL

> **Objetivo:** Detectar oportunidades de valor comparando cuotas de Versus (soft) con sharps (Circa, Pinnacle, FanDuel).

---

## Flujo del Sistema

```
┌────────────────────────────────────────────────────────────────┐
│  1. VERSUS (Selenium/Driver)                                   │
│     Polling continuo → Extrae partidos, mercados, cuotas       │
└──────────────────────────┬─────────────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────────────────┐
│  2. MAPEO DE FIXTURE                                           │
│     Buscar partido equivalente en RapidAPI                     │
│     Endpoints: /fixtures, /tournaments                          │
└──────────────────────────┬─────────────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────────────────┐
│  3. OBTENCIÓN DE ODDS SHARPS                                   │
│     Consultar cuotas de Circa/Pinnacle/FanDuel                 │
│     Endpoint: /odds                                             │
└──────────────────────────┬─────────────────────────────────────┘
                           │
                           ▼
┌────────────────────────────────────────────────────────────────┐
│  4. COMPARACIÓN Y DETECCIÓN DE VALOR                           │
│     Comparar: cuota SHARP (lado A) vs cuota VERSUS (lado B)    │
│     Donde lado B es el CONTRARIO de lado A                     │
│                                                                │
│     Ejemplo: Sharp Under @2.05 vs Versus Over @1.99            │
│     Arb% = (1 - 1/2.05 - 1/1.99) × 100                         │
│          = (1 - 0.4878 - 0.5025) × 100 = +0.97%                │
│                                                                │
│     Si Arb% ≥ -1% → VALOR DETECTADO → Apostar en Versus        │
└────────────────────────────────────────────────────────────────┘
```

---

## Endpoints Críticos para el Proyecto

### 1. `/fixtures` - Mapeo de Partidos

**¿Cuándo usarlo?**  
Después de que Versus nos da un partido (ej: "Chiefs vs Eagles"), necesitamos encontrar el `fixtureId` correspondiente en la API.

**Flujo:**
```
Versus dice: "Chiefs vs Eagles - 09/02/2026 23:30"
      │
      ▼
GET /fixtures?sportId=12&from=2026-02-09&to=2026-02-09
      │
      ▼
Buscar match por nombre de equipos y hora aproximada
      │
      ▼
Obtener fixtureId = "id1000001156418589"
```

**Ejemplo de Código:**
```python
async def find_fixture(home_team: str, away_team: str, date: str) -> str:
    """Encuentra el fixtureId que corresponde al partido de Versus."""
    fixtures = await api.get(
        "/fixtures",
        params={"sportId": 12, "from": date, "to": date}  # 12 = American Football
    )
    
    for f in fixtures:
        if (home_team.lower() in f["homeParticipant"]["participantName"].lower() and
            away_team.lower() in f["awayParticipant"]["participantName"].lower()):
            return f["fixtureId"]
    
    return None
```

**Frecuencia de uso:** Una vez por partido nuevo detectado en Versus.

---

### 2. `/odds` - Obtención de Cuotas Sharps ⭐⭐⭐

**¿Cuándo usarlo?**  
Para CADA mercado que Versus nos muestre, debemos obtener la cuota del sharp correspondiente.

**Flujo por Tipo de Mercado:**

| Tipo de Mercado   | Sharps a Consultar        | Estrategia                           |
| ----------------- | ------------------------- | ------------------------------------ |
| Spread, Total, ML | `circasports`, `pinnacle` | First-come (el primero que responda) |
| Player Props      | `fanduel`                 | Directo                              |

**Ejemplo Mercados Principales:**
```python
async def get_sharp_odds_main_market(fixture_id: str, market: str) -> float:
    """Obtiene cuota sharp para mercados principales usando first-come."""
    
    # Lanzar ambas consultas en paralelo
    tasks = [
        api.get("/odds", params={
            "fixtureId": fixture_id,
            "bookmakers": "circasports"
        }),
        api.get("/odds", params={
            "fixtureId": fixture_id,
            "bookmakers": "pinnacle"
        })
    ]
    
    done, pending = await asyncio.wait(tasks, return_when=asyncio.FIRST_COMPLETED)
    
    # Cancelar la que no llegó primero
    for task in pending:
        task.cancel()
    
    result = done.pop().result()
    return extract_odds_for_market(result, market)
```

**Ejemplo Player Props:**
```python
async def get_sharp_odds_prop(fixture_id: str, player: str, prop_type: str) -> float:
    """Obtiene cuota sharp para props usando solo FanDuel."""
    
    result = await api.get("/odds", params={
        "fixtureId": fixture_id,
        "bookmakers": "fanduel"
    })
    
    return extract_prop_odds(result, player, prop_type)
```

**Frecuencia de uso:** Cada vez que Versus actualiza una cuota (polling ~1-2s).

---

### 3. `/tournaments` - Configuración Inicial

**¿Cuándo usarlo?**  
Una vez al inicio para obtener los IDs de torneos NFL que nos interesan.

**Ejemplo:**
```python
async def get_nfl_tournament_id() -> int:
    """Obtiene el tournamentId de la NFL."""
    tournaments = await api.get("/tournaments", params={"sportId": 12})
    
    for t in tournaments:
        if "NFL" in t["tournamentName"]:
            return t["tournamentId"]
    
    return None

# Guardar en config
NFL_TOURNAMENT_ID = await get_nfl_tournament_id()  # ej: 1234
```

**Frecuencia de uso:** Una vez al arrancar el sistema.

---

### 4. `/bookmakers` - Validación de Disponibilidad

**¿Cuándo usarlo?**  
Al inicio para validar que los sharps que necesitamos están disponibles.

**Ejemplo:**
```python
REQUIRED_SHARPS = ["circasports", "pinnacle", "fanduel"]

async def validate_bookmakers():
    """Valida que todos los sharps requeridos están disponibles."""
    bookmakers = await api.get("/bookmakers")
    available_slugs = {b["slug"] for b in bookmakers}
    
    missing = set(REQUIRED_SHARPS) - available_slugs
    if missing:
        raise RuntimeError(f"Sharps no disponibles: {missing}")
    
    return True
```

**Frecuencia de uso:** Una vez al arrancar el sistema.

---

## Endpoints Secundarios (Opcional)

### `/settlements` - Tracking de Resultados

**Uso:** Después de que termina un partido, verificar qué apuestas ganaron/perdieron para tracking de ROI.

```python
async def check_bet_result(fixture_id: str, market: str, selection: str) -> str:
    """Verifica si una apuesta fue ganadora."""
    settlements = await api.get("/settlements", params={"fixtureId": fixture_id})
    
    for s in settlements["settlements"]:
        if s["marketName"] == market and selection in s["outcomeName"]:
            return s["result"]  # "won", "lost", "push"
    
    return "unknown"
```

### `/historical-odds` - Análisis de CLV

**Uso:** Después del partido, comparar la cuota a la que apostaste vs la cuota de cierre para medir CLV (Closing Line Value).

```python
async def calculate_clv(fixture_id: str, market: str, my_odds: float) -> float:
    """Calcula el Closing Line Value de una apuesta."""
    history = await api.get("/historical-odds", params={
        "fixtureId": fixture_id,
        "bookmakers": "pinnacle"
    })
    
    # Obtener última cuota (cierre)
    closing_odds = history["history"][-1]["pinnacle"]["odds"]
    
    # CLV = (my_odds / closing_odds - 1) * 100
    return (my_odds / closing_odds - 1) * 100
```

---

## Diagrama de Uso de Endpoints

```
                     INICIO DEL SISTEMA
                            │
            ┌───────────────┼───────────────┐
            ▼               ▼               ▼
     /bookmakers      /tournaments      /sports
    (validación)    (obtener NFL ID)   (obtener IDs)
            │               │               │
            └───────────────┴───────────────┘
                            │
                            ▼
                    SISTEMA ARRANCADO
                            │
                            ▼
        ┌───────────────────────────────────────┐
        │         LOOP PRINCIPAL                │
        │                                       │
        │  Versus polling → nuevo mercado       │
        │         │                             │
        │         ▼                             │
        │    /fixtures (mapear partido)         │
        │         │                             │
        │         ▼                             │
        │      /odds (obtener sharp)            │
        │         │                             │
        │         ▼                             │
        │    Calcular Arb% → Alertar            │
        │                                       │
        └───────────────────────────────────────┘
                            │
                   (cuando termina partido)
                            │
            ┌───────────────┴───────────────┐
            ▼                               ▼
      /settlements                   /historical-odds
    (resultado)                         (CLV)
```

---

## Optimización de Rate Limit

**Límite:** 7,200 requests/hora = 120/minuto = 2/segundo

**Estrategia:**
1. **Cachear fixtures:** El `fixtureId` no cambia, cachear mapeo por 1 hora.
2. **Batch requests:** Consultar múltiples bookmakers en una sola llamada (`bookmakers=circasports,pinnacle,fanduel`).
3. **Priorizar:** Solo consultar `/odds` para mercados que Versus tiene activos.

```python
# MAL - 3 requests
await api.get("/odds", params={"fixtureId": id, "bookmakers": "circasports"})
await api.get("/odds", params={"fixtureId": id, "bookmakers": "pinnacle"})
await api.get("/odds", params={"fixtureId": id, "bookmakers": "fanduel"})

# BIEN - 1 request
await api.get("/odds", params={"fixtureId": id, "bookmakers": "circasports,pinnacle,fanduel"})
```
