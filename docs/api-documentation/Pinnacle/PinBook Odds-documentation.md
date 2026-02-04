# PinBook Odds API - Documentation

PinBook Sport API is a RESTful service for getting pre-match and live odds from Pinnacle. Historical odds, score and results.

**Updates without delay.**

## Deportes Disponibles

- Soccer, Tennis, Basketball, Hockey, American Football, MMA, Baseball, Handball, Volleyball, Cricket
- 🎮 **Esports**: CS2 (CS:GO), Dota 2, LoL (League of Legends), Valorant, Rocket League

---

## 🚀 Conexión a la API

Para conectar la API a un proyecto, necesitas una API key para autenticar tus requests.

### Proveedores

#### ⭐ HugeAPI

HugeAPI-Portal – Servicio para crear API gateways que soporta OpenAPI Specification 3.0.

| Característica | Detalle |
|----------------|---------|
| OpenAPI Spec | ✅ |
| Pago Crypto | ✅ |
| Requests ilimitados | ✅ |
| Bandwidth ilimitado | ✅ |

🔗 **Conectar**: https://hugeapi.com/collection/pinnacle-odds

#### 🚀 RapidAPI

RapidAPI, el hub de APIs más grande del mundo, usado por más de 3 millones de desarrolladores.

| Característica | Detalle |
|----------------|---------|
| Plan gratuito | 550 req/mes |
| Método de pago | Tarjeta |

🔗 **Conectar**: https://rapidapi.com/tipsters/api/pinbook-odds

### Contacto

- 📬 **Soporte**: tipsters@rapi.one | https://t.me/api_tipsters
- ⚽ **Otras APIs de deportes**: https://rapi.one
- 📖 **Otras casas de apuestas**: https://oddsfe.com/

---

## Quickstart Guide

### Antes de usar

> [!IMPORTANT]
> Si no estás logueado en el sitio de Pinnacle, verás datos retrasados. **Esta API no tiene retraso de datos**.

### Obteniendo la lista de odds

#### 1. Obtener lista de deportes

Usa el endpoint `@List of sports`

#### 2. Obtener lista de mercados

Usa el endpoint `@List of markets` con `sport_id`

Parámetros disponibles:
- `event_type`: `prematch` o `live`
- `is_have_odds`: Filtrar eventos que tienen periodos

> [!NOTE]
> Los eventos prematch y live son diferentes.

**Response de ejemplo:**

```json
{
  "sport_id": 1,
  "sport_name": "Soccer",
  "last": 1745671020,
  "last_call": 1745671020,
  "events": [
    {
      "event_id": 1607709101,
      "sport_id": 1,
      "league_id": 1842,
      "league_name": "Germany - Bundesliga",
      "starts": "2025-04-26T13:30:00",
      "last": 1745671014,
      "home": "Bayern Munich",
      "away": "Mainz 05",
      "event_type": "prematch",
      "live_status_id": 2,
      "parent_id": null,
      "resulting_unit": "Regular",
      "is_actual": true,
      "is_have_odds": true,
      "is_have_periods": true,
      "is_have_open_markets": true,
      "periods": {
        "num_0": {
          "line_id": 3080353239,
          "number": 0,
          "description": "Match",
          "cutoff": "2025-04-26T13:30:00",
          "period_status": 1,
          "money_line": {
            "home": 1.228,
            "draw": 7.38,
            "away": 11.4
          },
          "spreads": {
            "-2.0": {
              "hdp": -2.0,
              "alt_line_id": null,
              "home": 1.99,
              "away": 1.917,
              "max": 10000.0
            }
          },
          "totals": {
            "3.75": {
              "points": 3.75,
              "alt_line_id": null,
              "over": 1.877,
              "under": 2.02,
              "max": 5000.0
            }
          },
          "team_total": {
            "home": { "points": 2.5, "over": 1.636, "under": 2.31 },
            "away": { "points": 0.5, "over": 1.558, "under": 2.49 }
          },
          "meta": {
            "number": 0,
            "max_spread": 10000.0,
            "max_money_line": 10000.0,
            "max_total": 5000.0,
            "max_team_total": 1500.0,
            "open_money_line": true,
            "open_spreads": true,
            "open_totals": true,
            "open_team_total": true
          }
        }
      }
    }
  ]
}
```

**Campos del Response:**

| Campo | Descripción |
|-------|-------------|
| `sport_id` | Sport ID |
| `sport_name` | Nombre del deporte |
| `last` | Timestamp de última modificación (usar como parámetro `since`) |
| `event_id` | Event ID |
| `league_id` | League ID |
| `league_name` | Nombre de la liga |
| `starts` | Hora de inicio |
| `home` / `away` | Nombres de los equipos |
| `event_type` | `prematch` o `live` |
| `live_status_id` | 0=Sin live, 1=Live, 2=Tendrá live en otro evento |
| `parent_id` | ID del evento padre (si existe) |
| `is_have_odds` | Si tiene odds disponibles |
| `period_status` | 1=online, 2=offline |

#### 3. Obtener mercados especiales

Para Player Props, Futures, Both Teams To Score, etc.

Usa el endpoint `@List of Special markets` con `sport_id`

```json
{
  "sport_id": 1,
  "sport_name": "Soccer",
  "last": 1745671020,
  "specials": [
    {
      "special_id": 1608338379,
      "sport_id": 1,
      "league_id": 1980,
      "event_id": 1607803934,
      "live_status": "prematch",
      "bet_type": "MULTI_WAY_HEAD_TO_HEAD",
      "name": "3-Way Handicap Bournemouth -2",
      "starts": "2025-04-27T13:00:00",
      "cutoff": "2025-04-27T13:00:00",
      "category": "Team Props",
      "status": "O",
      "event": {
        "id": 1607803934,
        "period_number": 0,
        "home": "Bournemouth",
        "away": "Manchester United"
      },
      "max_bet": 500.0,
      "open": true,
      "lines": {
        "c_1608338380": {
          "id": 1608338380,
          "name": "Bournemouth (-2)",
          "rot_num": 2824,
          "line_id": 4941359540,
          "price": 5.93,
          "handicap": null
        }
      }
    }
  ]
}
```

#### 4. Lista de eventos/archivo

Usa el endpoint `@List of archive events` con `sport_id`

#### 5. Historial de odds

Usa el endpoint `@Event details` con `event_id`

---

## Estados de Objetos

### Period Status

| Valor | Significado |
|-------|-------------|
| 1 | Online - periodo abierto para apuestas |
| 2 | Offline - periodo cerrado |

### Period Special Status

| Valor | Significado |
|-------|-------------|
| O | Líneas abiertas para apuestas |
| H | Temporalmente no disponible |
| I | Una o más líneas tienen círculo rojo (máximo reducido) |

### Period Results

| Valor | Significado |
|-------|-------------|
| 1 | Evento/periodo settled |
| 2 | Re-settled |
| 3 | Cancelado |
| 4 | Re-settled como cancelado |
| 5 | Evento eliminado |

---

## Uso del parámetro `since`

1. Llama al endpoint `@List of markets` **SIN** el parámetro `since`
   - Ejemplo: `/kit/v1/markets?sport_id=1`
   - Obtendrás TODOS los eventos y odds

2. En la respuesta obtendrás la propiedad `last` (ej: `1658948800`)

3. Usa ese valor como parámetro `since` en la siguiente llamada
   - Ejemplo: `/kit/v1/markets?sport_id=1&since=1658948800`

4. Obtendrás SOLO los eventos modificados después de ese timestamp

> [!WARNING]
> Debes usar siempre el parámetro `since` después de iniciar tu ciclo de programa. Solo puedes hacer requests sin `since` un máximo de 15 veces en 5 minutos.

---

## FAQ

### ¿El primer equipo es home o away?

El primer equipo **no siempre es el home**. Para determinarlo, usa el endpoint `@/kit/v1/leagues`:

```json
"home_team_type": "Team1"  // o "Team2"
```

### ¿Qué significan num_0, num_1, etc.?

Usa el endpoint `@kit/v1/meta-periods`:

| Key | Periodo |
|-----|---------|
| `num_0` | Match completo |
| `num_1` | 1st Half |
| `num_2` | 2nd Half |

### ¿Cuándo está abierto un mercado?

**Método 1:** Un mercado está abierto si:
- Period status = 1
- El mercado tiene odds
- El cutoff está en el futuro

**Método 2:** Verificar `['periods']['num_...']['meta']['open_...']`:

```json
"meta": {
  "open_money_line": true,
  "open_spreads": true,
  "open_totals": true,
  "open_team_total": false
}
```

### ¿Qué zona horaria usa la API?

Todas las horas están en **GMT (0)**.

### ¿Cómo saber si un evento terminó?

Usa los endpoints `@/kit/v1/archive` y `@/kit/v1/details` para verificar si el periodo fue settled o si el evento fue eliminado. Revisa los valores de `cutoff`.

---

## Code Samples

### RapidAPI - Python

```python
import requests
import json
import time

headers = {
    "x-rapidapi-key": "__YOUR_KEY__",
    "x-rapidapi-host": "pinbook-odds.p.rapidapi.com"
}

base_url = "https://pinbook-odds.p.rapidapi.com"
s = requests.Session()
s.headers.update(headers)

since_items = {}
all_events = {}

while True:
    for sport_id in [1]:  # endpoint /kit/v1/sports
        params = {
            'sport_id': sport_id,
            'is_have_odds': True,
            'since': since_items.get(sport_id)
        }
        print('[REQUEST] %s' % params)

        response = s.get(base_url + '/kit/v1/markets', params=params)
        if response.status_code != 200:
            raise Exception(response.status_code, response.text)

        result = json.loads(response.text)
        since_items[sport_id] = result['last']

        for event in result['events']:
            all_events[str(event['event_id'])] = event
            try:
                print('   %s: %s — %s %s' % (
                    event['league_name'], 
                    event['home'], 
                    event['away'], 
                    event['periods']['num_0']['money_line']
                ))
            except KeyError:
                pass

        print('Sport: %s' % result['sport_name'])
        print('Number of changes: %s' % len(result['events']))
        time.sleep(3)
```

### RapidAPI - PHP

```php
<?php
$headers = [];
$headers[] = "x-rapidapi-key: __YOUR_KEY__";
$headers[] = "x-rapidapi-host: pinbook-odds.p.rapidapi.com";

$baseUrl = "https://pinbook-odds.p.rapidapi.com";
$ch = curl_init();
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
curl_setopt($ch, CURLOPT_HTTPHEADER, $headers);
curl_setopt($ch, CURLOPT_ENCODING, "");

$sinceItems = [];
$allEvents = [];

while (true) {
    foreach ([1] as $sportId) {
        $params = [];
        $params['sport_id'] = $sportId;
        $params['is_have_odds'] = true;
        $params['since'] = $sinceItems[$sportId] ?? null;

        $queryString = http_build_query($params);
        curl_setopt($ch, CURLOPT_URL, $baseUrl . '/kit/v1/markets?' . $queryString);

        $response = curl_exec($ch);
        $result = json_decode($response, true);
        $sinceItems[$sportId] = $result['last'];

        foreach ($result['events'] as $event) {
            $allEvents[(string)$event['event_id']] = $event;
            if (isset($event['periods']['num_0']['money_line'])) {
                echo $event['league_name'] . ': ' . $event['home'] . 
                     ' — ' . $event['away'] . PHP_EOL;
            }
        }
        sleep(3);
    }
}
curl_close($ch);
```

### RapidAPI - JavaScript

```javascript
const axios = require('axios');

const headers = {
    "x-rapidapi-key": "__YOUR_KEY__",
    "x-rapidapi-host": "pinbook-odds.p.rapidapi.com"
};

const baseUrl = "https://pinbook-odds.p.rapidapi.com";
const axiosInstance = axios.create({ headers });

let sinceItems = {};
let allEvents = {};

const fetchData = async () => {
    while (true) {
        for (const sportId of [1]) {
            const params = {
                sport_id: sportId,
                is_have_odds: true,
                since: sinceItems[sportId]
            };

            try {
                const response = await axiosInstance.get(
                    `${baseUrl}/kit/v1/markets`, 
                    { params }
                );
                const result = response.data;
                sinceItems[sportId] = result.last;

                for (const event of result.events) {
                    allEvents[String(event.event_id)] = event;
                    try {
                        console.log(
                            event.league_name, 
                            event.home, 
                            event.away, 
                            event.periods.num_0.money_line
                        );
                    } catch (error) {}
                }

                console.log('Sport:', result.sport_name);
                console.log('Number of changes:', result.events.length);
                await new Promise(resolve => setTimeout(resolve, 3000));
            } catch (error) {
                console.error(error);
                await new Promise(resolve => setTimeout(resolve, 3000));
            }
        }
    }
};

fetchData();
```

### HugeAPI - Python

```python
import requests
import json
import time

headers = {
    "x-portal-apikey": "__YOUR_KEY__",
}

base_url = "https://pinnacle-odds-api.hgapi.top"
s = requests.Session()
s.headers.update(headers)

since_items = {}
all_events = {}

while True:
    for sport_id in [1]:
        params = {
            'sport_id': sport_id,
            'is_have_odds': True,
            'since': since_items.get(sport_id)
        }
        
        response = s.get(base_url + '/kit/v1/markets', params=params)
        if response.status_code != 200:
            raise Exception(response.status_code, response.text)

        result = json.loads(response.text)
        since_items[sport_id] = result['last']

        for event in result['events']:
            all_events[str(event['event_id'])] = event

        print('Sport: %s' % result['sport_name'])
        print('Number of changes: %s' % len(result['events']))
        time.sleep(3)
```

---

## API Endpoints Reference

### Autenticación

| Tipo | Parámetro | Ejemplo |
|------|-----------|---------|
| API Key en Headers | `x-portal-apikey` | `curl --header 'x-portal-apikey: YOUR_KEY'` |
| API Key en URL | Query param | `?x-portal-apikey=YOUR_KEY` |

**Servidor principal**: `https://pinnacle-odds-api.hgapi.top`

### Endpoints Disponibles

| Método | Endpoint | Descripción |
|--------|----------|-------------|
| GET | `/kit/v1/betting-status` | Estado del servidor Pinnacle |
| GET | `/kit/v1/sports` | Lista de deportes |
| GET | `/kit/v1/meta-periods` | Lista de periodos |
| GET | `/kit/v1/leagues` | Lista de ligas |
| GET | `/kit/v1/special-markets` | Mercados especiales |
| GET | `/kit/v1/markets` | Lista de mercados/odds |
| GET | `/kit/v1/details` | Detalles de evento + historial |
| GET | `/kit/v1/archive` | Eventos archivados |

### Parámetros Comunes

| Parámetro | Tipo | Descripción |
|-----------|------|-------------|
| `sport_id` | integer | ID del deporte (1-29) |
| `since` | integer | UTC timestamp para obtener solo cambios |
| `league_ids` | integer | ID de liga específica |
| `event_ids` | integer | ID de evento específico |
| `event_type` | string | `prematch` o `live` |
| `is_have_odds` | boolean | Filtrar solo eventos con odds |

---

## Schemas

### Sport

```json
{
  "id": 1,
  "p_id": 29,
  "name": "Soccer",
  "last": 1649534641,
  "special_last": 1680610842,
  "last_call": 1680610842
}
```

### Event

```json
{
  "event_id": 1581573400,
  "sport_id": 1,
  "league_id": 1863,
  "league_name": "Club Friendlies",
  "starts": "2023-11-05T18:00:00",
  "last": 1649534641,
  "home": "Deportes Concepcion",
  "away": "Nublense",
  "event_type": "live",
  "parent_id": 1581570826,
  "resulting_unit": "Regular",
  "is_have_odds": true,
  "periods": [...],
  "period_results": [...]
}
```

### MoneyLine

```json
{
  "home": 2.27,
  "draw": 3.67,
  "away": 3.17
}
```

### Total

```json
{
  "points": 2.75,
  "alt_line_id": 37509778740,
  "over": 1.892,
  "under": 2.01,
  "max": 3000
}
```
