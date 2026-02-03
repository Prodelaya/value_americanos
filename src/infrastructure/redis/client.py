"""
Cliente Redis async.

Clase principal: RedisClient
- __init__(url)
- connect() -> None
- disconnect() -> None
- exists(key) -> bool
- set_with_ttl(key, value, ttl_seconds) -> None
- delete(key) -> None
- get(key) -> str | None

Usos:
- Deduplicación de alertas (TTL dinámico)
- Caché de fixture_ids de RapidAPI (TTL 24h)
- Rate limiting (opcional)

TODO: Implementar en Fase 1.5
"""

# Dependencias:
# - redis.asyncio
