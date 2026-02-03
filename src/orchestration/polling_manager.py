"""
Polling Manager - Gestión de ciclos de scraping.

Clase: PollingManager
- __init__(versus_scraper, rapidapi_client, odds_repo, settings)
- start() -> None
- stop() -> None

Estrategia de polling:
| Origen    | Frecuencia    | Trigger               |
|-----------|---------------|-----------------------|
| Versus    | Cada 2 seg    | Continuo              |
| RapidAPI  | Bajo demanda  | Cambio en Versus      |

Flujo:
1. Scrape Versus cada N segundos
2. Detectar cambios vs estado anterior
3. Si hay cambios Y hay budget de API → fetch sharps
4. Publicar evento odds_updated

Budget management (tier gratuito 200 req/mes):
- Contador de requests usados
- Priorizar partidos próximos a empezar
- Alertar cuando quede poco budget

TODO: Implementar en Fase 6.2
"""

# Dependencias:
# - src.infrastructure.scrapers.versus.VersusScraper
# - src.infrastructure.api_clients.rapidapi_odds.RapidAPIOddsClient
# - src.infrastructure.database.repositories.odds.OddsRepository
# - src.orchestration.event_bus.EventBus
