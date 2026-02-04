# Plan de Scraping NBA - Versus.es

> **Objetivo:** Extraer cuotas de Versus.es para NBA (mercados principales: Ganador, Spreads, Totales) para detectar valor comparando con sharps (Circa, Pinnacle) vía RapidAPI.

---

## Arquitectura del Sistema

```
┌─────────────────────────────────────────────────────────────┐
│  VERSUS.ES (Playwright/Selenium)                            │
│  Scraping continuo → Extrae partidos NBA, mercados, cuotas  │
└──────────────────────────┬──────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│  ODDS-API.IO (odds-api1.p.rapidapi.com)                      │
│  Consultar: Circa Sports, bookies españolas                 │
│  Free tier: 100 req/día                                      │
├─────────────────────────────────────────────────────────────┤
│  PINBOOK ODDS (pinbook-odds.p.rapidapi.com)                  │
│  Consultar: Pinnacle (datos detallados)                     │
│  Free tier: 550 req/mes (~18/día)                            │
└─────────────────────────────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────┐
│  DETECTOR DE VALOR                                          │
│  Comparar: SHARP (lado A) vs VERSUS (lado B contrario)      │
│  Ej: Sharp Under @2.05 vs Versus Over @1.99                 │
│  Arb% = (1 - 1/2.05 - 1/1.99) × 100 = +0.97%                │
│  Si Arb% ≥ -1% → ALERTAR (apostar en Versus)                │
└─────────────────────────────────────────────────────────────┘
```

---

## Análisis DOM de Versus.es

### URLs Base

| Tipo | URL Template |
|------|--------------|
| Lista partidos NBA | `https://www.versus.es/apuestas/sports/basketball/competitions/465579/matches` |
| Evento individual | `https://www.versus.es/apuestas/sports/basketball/events/{eventId}` |

### Estructura DOM - Lista de Partidos

```
┌────────────────────────────────────────────────────────────┐
│ Partido (link a.EventListItemDetails)                      │
│   href="/events/{eventId}" ← ID del evento                 │
├────────────────────────────────────────────────────────────┤
│ ┌──────────────┬──────────────┬──────────────┐             │
│ │   SPREAD     │    TOTAL     │   GANADOR    │             │
│ ├──────────────┼──────────────┼──────────────┤             │
│ │ ta-Selection │ ta-Selection │ ta-Selection │             │
│ │ ButtonView   │ ButtonView   │ ButtonView   │             │
│ │              │              │              │             │
│ │ -6.5 @ 1.90  │ O215.5 @1.90 │    1.65      │             │
│ │ +6.5 @ 1.90  │ U215.5 @1.90 │    2.35      │             │
│ └──────────────┴──────────────┴──────────────┘             │
└────────────────────────────────────────────────────────────┘
```

### Selectores CSS Clave

| Elemento | Selector |
|----------|----------|
| **Link del partido** | `a.EventListItemDetails` |
| **ID del evento** | `href` attribute → `/events/{id}` |
| **Equipos** | Texto dentro del link o `.ta-clickableParticipants` |
| **Botón de cuota** | `div.ta-SelectionButtonView` |
| **Línea/Hándicap** | `div.ta-specification_text` (dentro del botón) |
| **Precio (odds)** | `div.ta-price_text` (dentro del botón) |
| **Header de mercado** | `div.ta-GroupHeader` o `div.ta-ExpandableViewHeader` |
| **Tab de mercados** | `div.ta-ButtonBarItem` |

### Estructura del Botón de Cuota

```html
<div class="ta-SelectionButtonView">
  <div class="ta-specification_text">-6.5</div>  <!-- Línea -->
  <div class="ta-price_text">1.90</div>          <!-- Cuota -->
</div>
```

---

## Propuesta de Implementación

### 1. Scraper de Lista de Partidos

```python
from playwright.async_api import async_playwright

class VersusNBAScraper:
    NBA_COMPETITION_URL = "https://www.versus.es/apuestas/sports/basketball/competitions/465579/matches"
    
    async def get_all_matches(self) -> list[dict]:
        """Extrae lista de partidos con cuotas de mercados principales."""
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)
            page = await browser.new_page()
            await page.goto(self.NBA_COMPETITION_URL)
            await page.wait_for_selector("a.EventListItemDetails", timeout=10000)
            
            matches = await page.query_selector_all("a.EventListItemDetails")
            results = []
            
            for match in matches:
                event_id = await self._extract_event_id(match)
                teams = await self._extract_teams(match)
                
                # Extraer cuotas de cada mercado
                odds_buttons = await match.query_selector_all(".ta-SelectionButtonView")
                odds_data = await self._parse_odds_buttons(odds_buttons)
                
                results.append({
                    "event_id": event_id,
                    "home_team": teams["home"],
                    "away_team": teams["away"],
                    "markets": odds_data
                })
            
            await browser.close()
            return results
```

### 2. Parser de Cuotas

```python
async def _parse_odds_buttons(self, buttons: list) -> dict:
    """
    Parsea botones de cuota a estructura de mercados.
    
    Orden típico en Versus (6 botones por partido):
    [0-1]: Spread (home/away)
    [2-3]: Total (over/under)
    [4-5]: Moneyline (home/away)
    """
    markets = {
        "spread": {"home": {}, "away": {}},
        "total": {"over": {}, "under": {}},
        "moneyline": {"home": {}, "away": {}}
    }
    
    for i, btn in enumerate(buttons):
        line = await btn.query_selector(".ta-specification_text")
        price = await btn.query_selector(".ta-price_text")
        
        line_text = await line.text_content() if line else None
        price_text = await price.text_content() if price else None
        
        # Mapear según posición
        if i == 0:  # Spread home
            markets["spread"]["home"] = {"line": line_text, "price": float(price_text)}
        elif i == 1:  # Spread away
            markets["spread"]["away"] = {"line": line_text, "price": float(price_text)}
        # ... etc
    
    return markets
```

### 3. Estructura de Datos Propuesta

```python
from dataclasses import dataclass
from datetime import datetime

@dataclass
class VersusMatch:
    event_id: str           # "25919559"
    home_team: str          # "New Orleans Pelicans"
    away_team: str          # "Charlotte Hornets"
    start_time: datetime    # Fecha/hora del partido

@dataclass
class VersusOdds:
    event_id: str
    market_type: str        # "spread", "total", "moneyline"
    selection: str          # "home", "away", "over", "under"
    line: float | None      # -6.5, 218.5 (None para moneyline)
    price: float            # 1.90 (cuota decimal)
    timestamp: datetime     # Hora de extracción
```

---

## Mercados Disponibles en Versus NBA

| Mercado | Nombre en Versus | Estructura |
|---------|------------------|------------|
| **Moneyline** | "Resultado Partido" | Solo precio |
| **Spread** | "Líneas de Juego" → Hándicap | Línea + Precio |
| **Total** | "Líneas de Juego" → Total | Más/Menos + Línea + Precio |
| **Handicap Alt** | "Hándicap Alternativo" | Línea + Precio (varios) |
| **Total Alt** | "Total de Puntos Alternativo" | Línea + Precio (varios) |

---

## Adaptación desde NFL

### Cambios Necesarios

| Componente | NFL | NBA |
|------------|-----|-----|
| Competition ID | (a confirmar) | `465579` |
| Sport ID (RapidAPI) | `12` | `18` |
| Torneos | NFL | NBA, competiciones secundarias |
| Timing | Semanal (dom-lun) | Diario (múltiples partidos) |

### Código a Modificar

```python
# config.py
SPORT_CONFIG = {
    "nba": {
        "versus_competition_id": "465579",
        "rapidapi_sport_id": 18,
        "polling_interval": 5,  # segundos (más partidos = menos agresivo)
    },
    "nfl": {
        "versus_competition_id": "TBD",
        "rapidapi_sport_id": 12,
        "polling_interval": 2,
    }
}
```

---

## Verificación Necesaria

### APIs - Confirmar Disponibilidad NBA

**Odds-API.io:**
```bash
# Verificar deportes disponibles
curl "https://api.odds-api.io/v3/sports"

# Verificar eventos NBA
curl "https://api.odds-api.io/v3/events?apiKey=KEY&sport=basketball&league=usa-nba"

# Verificar bookmakers disponibles
curl "https://api.odds-api.io/v3/bookmakers"
```

**PinBook Odds:**
```bash
# Headers requeridos:
# x-rapidapi-key: YOUR_KEY
# x-rapidapi-host: pinbook-odds.p.rapidapi.com

# Verificar deportes (Basketball = sport_id 4)
GET /kit/v1/sports

# Verificar mercados NBA
GET /kit/v1/markets?sport_id=4&is_have_odds=true
```

---

## Consideraciones Técnicas

### Bot Detection de Versus

- Usar headers realistas (`User-Agent`, `Accept-Language`)
- Delays aleatorios entre requests (1-3 segundos)
- Rotar User-Agents si es necesario
- Considerar proxy rotation para scraping intensivo

### Gestión de Mercados Suspendidos

```python
# Detectar si un mercado está suspendido
is_suspended = "inactive" in button.get_attribute("class")
```

### Manejo de Redirecciones

Versus puede redirigir IDs de eventos antiguos a eventos activos. Verificar URL final después de navegación.

---

## Próximos Pasos

- [ ] Confirmar sportId=18 en RapidAPI devuelve NBA
- [ ] Verificar disponibilidad de Circa/Pinnacle para basketball
- [ ] Implementar scraper base con Playwright
- [ ] Crear parser de mercados principales
- [ ] Adaptar detector de valor de NFL a NBA
- [ ] Testing con partidos en vivo