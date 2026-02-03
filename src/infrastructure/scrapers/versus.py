"""
Scraper de Versus.es - IMPLEMENTACIÓN INICIAL

Este scraper es la primera implementación del modelo extensible.
El sistema está diseñado para soportar múltiples bookmakers y deportes.

SCOPE INICIAL:
- Bookmaker: Versus.es (soft)
- Deporte: Basketball (NBA)
- Mercados: Moneyline, Spread, Total

EXTENSIBILIDAD FUTURA:
- Más deportes: NFL, Soccer, Tennis, etc.
- Más mercados: Player props, Quarter lines, etc.
- El patrón se replica para nuevos scrapers

Clase: VersusScraper(BaseScraper)
- scrape() -> list[VersusMatch]
- scrape_match_odds(event_id) -> dict

URL base NBA: https://www.versus.es/apuestas/sports/basketball/competitions/465579/matches

Selectores CSS (documentados en docs/scraping-plan.md):
- Link del partido: a.EventListItemDetails
- Botón de cuota: div.ta-SelectionButtonView
- Línea/Hándicap: div.ta-specification_text
- Precio (odds): div.ta-price_text

Datos a extraer por partido:
- event_id (del href)
- home_team, away_team
- Cuotas: Moneyline, Spread, Total
  - selection (home/away/over/under)
  - line (si aplica)
  - price

Consideraciones:
- Versus es SPA, esperar renders JavaScript
- Orden mercados: Spread → Total → Moneyline
- Detectar mercados suspendidos (clase "inactive")
- Reintentos con backoff exponencial

TODO: Implementar en Fase 2.2
"""

# Dependencias:
# - src.infrastructure.scrapers.base.BaseScraper
# - playwright.async_api
