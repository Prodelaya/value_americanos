"""
Deduplicador de alertas.

Evita enviar alertas duplicadas usando Redis como store.

Clase principal: Deduplicator
- __init__(redis_client)
- is_duplicate(alert) -> bool
- mark_sent(alert, ttl_seconds)

Key format:
    alert:{fixture_id}:{market_type}:{selection}:{line}

Estrategia de TTL:
- Basado en tiempo hasta inicio del partido
- Mínimo 30 minutos
- Máximo hasta 5 minutos después del inicio

TODO: Implementar en Fase 5.1
- Generación de key única
- Verificación de existencia
- Marcado con TTL dinámico
"""

# Dependencias:
# - src.infrastructure.redis.client.RedisClient
# - src.core.models.ValueAlert
