"""
Cliente para RapidAPI Odds (odds-api1.p.rapidapi.com).

Este cliente es parte de la arquitectura extensible para obtener cuotas
de bookmakers sharps desde múltiples fuentes.

SCOPE INICIAL:
- Deporte: NBA (Basketball, sport_id: 18)
- Bookmakers sharps: Pinnacle, Circa Sports
- Mercados: Main markets (Moneyline, Spread, Total)

EXTENSIBILIDAD FUTURA:
- Más deportes: NFL (12), Soccer (10), Tennis, etc.
- Más sharps: Bookmaker, CRIS, etc.
- Más mercados: Props, alternativas, etc.

Clase: RapidAPIOddsClient(BaseAPIClient)
- get_fixtures(sport_id, date_from, date_to) -> list[Fixture]
- get_odds(fixture_id, bookmakers) -> list[Odds]
- get_fixture_id(sport_id, home_team, away_team, date) -> str | None

Endpoints usados:
- GET /fixtures: Obtener fixture_id por deporte y fecha
- GET /odds: Obtener cuotas de bookmakers específicos

Headers requeridos:
- X-RapidAPI-Key: {api_key}
- X-RapidAPI-Host: odds-api1.p.rapidapi.com

Configuración (documentada en docs/api-documentation.md):
- Sport IDs: NBA=18, NFL=12, Soccer=10
- Bookmakers sharps: pinnacle, circasports
- Solo pedir bookmakers necesarios (reduce tamaño respuesta)

Caché de fixture_ids:
- Guardar en Redis: fixture:{sport}:{home}:{away}:{date}
- TTL: 24 horas (fixtures no cambian)

Team mapping:
- Nombres difieren entre Versus y RapidAPI
- Diccionario de aliases + fuzzy matching fallback

Rate limiting (tier gratuito):
- 200 requests/mes total
- 1000 requests/hora

TODO: Implementar en Fase 3.2, 3.3, 3.4
"""

# Dependencias:
# - src.infrastructure.api_clients.base.BaseAPIClient
# - src.infrastructure.redis.client.RedisClient
