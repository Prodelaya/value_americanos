"""
Event Bus - Pub/Sub interno.

Clase: EventBus
- subscribe(event_type, handler) -> None
- publish(event_type, data) -> None

Eventos del sistema:
- odds_updated: Cuando se actualizan cuotas
- value_detected: Cuando se detecta valor
- alert_sent: Cuando se envía alerta

Beneficios:
- Desacopla componentes
- Facilita testing
- No requiere infraestructura externa
- Permite agregar listeners sin modificar código existente

TODO: Implementar en Fase 6.1
"""

# Dependencias:
# - asyncio
# - typing.Callable, Awaitable
