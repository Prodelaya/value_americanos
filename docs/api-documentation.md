# RapidAPI Odds API - Documentación Completa

> **API:** odds-api1.p.rapidapi.com  
> **Plan:** Ultra ($49/mes)  
> **Rate Limit:** 7,200 requests/hora (50,000/mes)

---

## Configuración

### Headers Requeridos

```python
headers = {
    'x-rapidapi-key': 'TU_API_KEY_AQUI',
    'x-rapidapi-host': 'odds-api1.p.rapidapi.com'
}
```

---

## Endpoints Disponibles

### 1. `/bookmakers`
Lista todas las casas de apuestas disponibles.

```
GET /bookmakers
```

**Parámetros:** Ninguno

**Ejemplo de Respuesta:**
```json
[
  {
    "bookmakerName": "Pinnacle Sports",
    "slug": "pinnacle",
    "liveOdds": true,
    "cloneOf": null
  },
  {
    "bookmakerName": "Circa Sports",
    "slug": "circasports",
    "liveOdds": true,
    "cloneOf": null
  },
  {
    "bookmakerName": "FanDuel",
    "slug": "fanduel",
    "liveOdds": true,
    "cloneOf": null
  }
]
```

| Campo           | Tipo        | Descripción                                |
| --------------- | ----------- | ------------------------------------------ |
| `bookmakerName` | string      | Nombre completo de la casa de apuestas     |
| `slug`          | string      | Identificador único para usar en consultas |
| `liveOdds`      | boolean     | Si ofrece cuotas en vivo                   |
| `cloneOf`       | string/null | Si es clon de otra casa (mismas líneas)    |

---

### 2. `/sports`
Lista todos los deportes disponibles.

```
GET /sports
```

**Parámetros:** Ninguno

**Ejemplo de Respuesta:**
```json
[
  {
    "sportId": 11,
    "sportName": "Basketball"
  },
  {
    "sportId": 12,
    "sportName": "American Football"
  },
  {
    "sportId": 10,
    "sportName": "Soccer"
  }
]
```

| Campo       | Tipo   | Descripción                                    |
| ----------- | ------ | ---------------------------------------------- |
| `sportId`   | int    | ID único del deporte (usar en otros endpoints) |
| `sportName` | string | Nombre del deporte                             |

---

### 3. `/tournaments`
Lista torneos por deporte.

```
GET /tournaments?sportId={sportId}
```

**Parámetros:**

| Parámetro | Tipo | Requerido | Descripción                               |
| --------- | ---- | --------- | ----------------------------------------- |
| `sportId` | int  | ✅         | ID del deporte (ej: 12=American Football) |

**Ejemplo de Respuesta:**
```json
[
  {
    "tournamentId": 1234,
    "tournamentName": "NFL",
    "category": "USA",
    "sportId": 12
  },
  {
    "tournamentId": 5678,
    "tournamentName": "NCAA Football",
    "category": "USA",
    "sportId": 12
  }
]
```

| Campo            | Tipo   | Descripción             |
| ---------------- | ------ | ----------------------- |
| `tournamentId`   | int    | ID único del torneo     |
| `tournamentName` | string | Nombre del torneo/liga  |
| `category`       | string | País/región             |
| `sportId`        | int    | ID del deporte asociado |

---

### 4. `/participants`
Lista equipos/participantes por deporte.

```
GET /participants?sportId={sportId}
```

**Parámetros:**

| Parámetro | Tipo | Requerido | Descripción    |
| --------- | ---- | --------- | -------------- |
| `sportId` | int  | ✅         | ID del deporte |

**Ejemplo de Respuesta:**
```json
[
  {
    "participantId": 101,
    "participantName": "Kansas City Chiefs",
    "sportId": 12
  },
  {
    "participantId": 102,
    "participantName": "Philadelphia Eagles",
    "sportId": 12
  }
]
```

---

### 5. `/players`
Lista jugadores por deporte.

```
GET /players?sportId={sportId}
```

**Parámetros:**

| Parámetro | Tipo | Requerido | Descripción    |
| --------- | ---- | --------- | -------------- |
| `sportId` | int  | ✅         | ID del deporte |

**Ejemplo de Respuesta:**
```json
[
  {
    "playerId": 50001,
    "playerName": "Patrick Mahomes",
    "teamId": 101,
    "position": "QB"
  }
]
```

---

### 6. `/markets`
Lista todos los tipos de mercado disponibles.

```
GET /markets
```

**Parámetros:** Ninguno

**Ejemplo de Respuesta:**
```json
[
  {
    "marketId": 1,
    "marketName": "Moneyline"
  },
  {
    "marketId": 2,
    "marketName": "Spread"
  },
  {
    "marketId": 3,
    "marketName": "Total (Over/Under)"
  },
  {
    "marketId": 10,
    "marketName": "Player Props - Passing Yards"
  }
]
```

---

### 7. `/fixtures` ⭐
Lista partidos/eventos con múltiples filtros.

```
GET /fixtures?sportId={sportId}&from={date}&to={date}
GET /fixtures?tournamentId={tournamentId}
GET /fixtures?participantId={participantId}
```

**Parámetros:**

| Parámetro       | Tipo | Requerido | Descripción               |
| --------------- | ---- | --------- | ------------------------- |
| `sportId`       | int  | ❌         | ID del deporte            |
| `from`          | date | ❌         | Fecha inicio (YYYY-MM-DD) |
| `to`            | date | ❌         | Fecha fin (YYYY-MM-DD)    |
| `tournamentId`  | int  | ❌         | ID del torneo específico  |
| `participantId` | int  | ❌         | ID del equipo específico  |

**Ejemplo de Respuesta:**
```json
[
  {
    "fixtureId": "id1000001156418589",
    "startTime": "2026-02-09T23:30:00Z",
    "status": "upcoming",
    "homeParticipant": {
      "participantId": 101,
      "participantName": "Kansas City Chiefs"
    },
    "awayParticipant": {
      "participantId": 102,
      "participantName": "Philadelphia Eagles"
    },
    "tournament": {
      "tournamentId": 1234,
      "tournamentName": "NFL"
    }
  }
]
```

| Campo             | Tipo    | Descripción                            |
| ----------------- | ------- | -------------------------------------- |
| `fixtureId`       | string  | ID único del partido (usar en `/odds`) |
| `startTime`       | ISO8601 | Hora de inicio en UTC                  |
| `status`          | string  | Estado: upcoming, live, finished       |
| `homeParticipant` | object  | Equipo local                           |
| `awayParticipant` | object  | Equipo visitante                       |
| `tournament`      | object  | Liga/torneo del partido                |

---

### 8. `/odds` ⭐⭐ (Principal)
Obtiene cuotas de un partido específico.

```
GET /odds?fixtureId={fixtureId}&bookmakers={bookmakers}
```

**Parámetros:**

| Parámetro    | Tipo   | Requerido | Descripción                                                   |
| ------------ | ------ | --------- | ------------------------------------------------------------- |
| `fixtureId`  | string | ✅         | ID del partido (ej: "id1000001156418589")                     |
| `bookmakers` | string | ❌         | Slugs separados por coma (ej: "pinnacle,fanduel,circasports") |

**Ejemplo de Petición:**
```
GET /odds?fixtureId=id1000001156418589&bookmakers=pinnacle,fanduel,circasports
```

**Ejemplo de Respuesta:**
```json
{
  "fixtureId": "id1000001156418589",
  "markets": [
    {
      "marketName": "Spread",
      "marketId": 2,
      "outcomes": [
        {
          "outcomeName": "Kansas City Chiefs",
          "handicap": -1.5,
          "odds": {
            "pinnacle": 1.91,
            "fanduel": 1.87,
            "circasports": 1.90
          }
        },
        {
          "outcomeName": "Philadelphia Eagles",
          "handicap": 1.5,
          "odds": {
            "pinnacle": 1.93,
            "fanduel": 1.95,
            "circasports": 1.94
          }
        }
      ]
    },
    {
      "marketName": "Total",
      "marketId": 3,
      "outcomes": [
        {
          "outcomeName": "Over",
          "handicap": 49.5,
          "odds": {
            "pinnacle": 1.92,
            "fanduel": 1.91,
            "circasports": 1.91
          }
        },
        {
          "outcomeName": "Under",
          "handicap": 49.5,
          "odds": {
            "pinnacle": 1.92,
            "fanduel": 1.93,
            "circasports": 1.93
          }
        }
      ]
    }
  ]
}
```

| Campo         | Tipo   | Descripción                                      |
| ------------- | ------ | ------------------------------------------------ |
| `marketName`  | string | Tipo de mercado (Spread, Total, Moneyline, etc.) |
| `outcomes`    | array  | Lista de selecciones posibles                    |
| `outcomeName` | string | Nombre de la selección                           |
| `handicap`    | float  | Línea/handicap (para spreads y totales)          |
| `odds`        | object | Cuotas por casa de apuestas (decimal)            |

---

### 9. `/odds-by-tournaments` ⭐ (Para múltiples partidos)
Obtiene cuotas de todos los partidos de un torneo.

```
GET /odds-by-tournaments?bookmaker={bookmaker}&tournamentIds={ids}&verbosity={level}
```

**Parámetros:**

| Parámetro       | Tipo   | Requerido | Descripción                                      |
| --------------- | ------ | --------- | ------------------------------------------------ |
| `bookmaker`     | string | ✅         | Slug de la casa (ej: "pinnacle")                 |
| `tournamentIds` | string | ✅         | IDs de torneos separados por coma                |
| `verbosity`     | int    | ❌         | Nivel de detalle (1=básico, 2=medio, 3=completo) |

**Ejemplo de Respuesta (verbosity=1):**
```json
[
  {
    "fixtureId": "id1000001156418589",
    "homeTeam": "Kansas City Chiefs",
    "awayTeam": "Philadelphia Eagles",
    "startTime": "2026-02-09T23:30:00Z",
    "markets": {
      "spread": {"home": -1.5, "homeOdds": 1.91, "awayOdds": 1.93},
      "total": {"line": 49.5, "overOdds": 1.92, "underOdds": 1.92}
    }
  }
]
```

---

### 10. `/settlements`
Resultados finales de mercados (para tracking).

```
GET /settlements?fixtureId={fixtureId}
```

**Parámetros:**

| Parámetro   | Tipo   | Requerido | Descripción    |
| ----------- | ------ | --------- | -------------- |
| `fixtureId` | string | ✅         | ID del partido |

**Ejemplo de Respuesta:**
```json
{
  "fixtureId": "id1000001156418589",
  "settlements": [
    {
      "marketName": "Spread",
      "outcomeName": "Kansas City Chiefs -1.5",
      "result": "won"
    },
    {
      "marketName": "Total",
      "outcomeName": "Over 49.5",
      "result": "lost"
    }
  ]
}
```

---

### 11. `/scores`
Marcadores de partidos.

```
GET /scores?fixtureId={fixtureId}
```

**Parámetros:**

| Parámetro   | Tipo   | Requerido | Descripción    |
| ----------- | ------ | --------- | -------------- |
| `fixtureId` | string | ✅         | ID del partido |

**Ejemplo de Respuesta:**
```json
{
  "fixtureId": "id1000001156418589",
  "status": "finished",
  "homeScore": 38,
  "awayScore": 35,
  "periods": [
    {"period": "Q1", "homeScore": 7, "awayScore": 10},
    {"period": "Q2", "homeScore": 14, "awayScore": 7},
    {"period": "Q3", "homeScore": 10, "awayScore": 11},
    {"period": "Q4", "homeScore": 7, "awayScore": 7}
  ]
}
```

---

### 12. `/historical-odds`
Histórico de cuotas de un partido.

```
GET /historical-odds?fixtureId={fixtureId}&bookmakers={bookmakers}
```

**Parámetros:**

| Parámetro    | Tipo   | Requerido | Descripción              |
| ------------ | ------ | --------- | ------------------------ |
| `fixtureId`  | string | ✅         | ID del partido           |
| `bookmakers` | string | ❌         | Slugs separados por coma |

**Ejemplo de Respuesta:**
```json
{
  "fixtureId": "id1000001156418589",
  "history": [
    {
      "timestamp": "2026-02-07T10:00:00Z",
      "market": "Spread",
      "pinnacle": {"line": -2.5, "odds": 1.90}
    },
    {
      "timestamp": "2026-02-08T15:00:00Z",
      "market": "Spread",
      "pinnacle": {"line": -1.5, "odds": 1.91}
    }
  ]
}
```

---

## Ejemplo Completo en Python

```python
import httpx
import asyncio
from typing import Optional

class OddsAPI:
    BASE_URL = "https://odds-api1.p.rapidapi.com"
    
    def __init__(self, api_key: str):
        self.headers = {
            'x-rapidapi-key': api_key,
            'x-rapidapi-host': 'odds-api1.p.rapidapi.com'
        }
    
    async def get_odds(self, fixture_id: str, bookmakers: list[str]) -> dict:
        """Obtiene cuotas de un partido para bookmakers específicos."""
        async with httpx.AsyncClient() as client:
            params = {
                "fixtureId": fixture_id,
                "bookmakers": ",".join(bookmakers)
            }
            response = await client.get(
                f"{self.BASE_URL}/odds",
                headers=self.headers,
                params=params
            )
            return response.json()
    
    async def get_fixtures(self, sport_id: int, tournament_id: Optional[int] = None) -> list:
        """Obtiene lista de partidos."""
        async with httpx.AsyncClient() as client:
            params = {"sportId": sport_id}
            if tournament_id:
                params["tournamentId"] = tournament_id
            response = await client.get(
                f"{self.BASE_URL}/fixtures",
                headers=self.headers,
                params=params
            )
            return response.json()

# Uso
api = OddsAPI("TU_API_KEY")
odds = await api.get_odds("id1000001156418589", ["pinnacle", "circasports", "fanduel"])
```

---

## Sharps Disponibles para el Proyecto

| Sharp        | Slug           | Uso en Proyecto              |
| ------------ | -------------- | ---------------------------- |
| Circa Sports | `circasports`  | ✅ Main markets (first-come)  |
| Pinnacle     | `pinnacle`     | ✅ Main markets (first-come)  |
| FanDuel      | `fanduel`      | ✅ Player props               |
| DraftKings   | `draftkings`   | ⚪ Disponible, no usado       |
| Bookmaker.eu | `bookmaker.eu` | ⚪ Disponible como referencia |