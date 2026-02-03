"""
Modelos de dominio del sistema.

DISEÑO EXTENSIBLE:
El esquema de datos está diseñado para soportar múltiples deportes,
mercados y bookmakers. La estructura es genérica y no está acoplada
a NBA, Versus o ningún bookie específico.

Entidades principales:
- OddsSnapshot: Cuota en un momento dado (cualquier deporte/mercado)
- ValueAlert: Oportunidad de valor detectada
- ValueTier: Enum de clasificación (RED, ORANGE, YELLOW, GREEN)
- Fixture: Partido/evento deportivo
- Bookmaker: Casa de apuestas (soft o sharp)
- MarketType: Tipo de mercado (Moneyline, Spread, Total, Props, etc.)
- Sport: Deporte (Basketball, Football, Soccer, etc.)

SCOPE INICIAL:
- Sport: Basketball (NBA)
- Markets: Moneyline, Spread, Total
- Soft: Versus
- Sharps: Pinnacle, Circa

Consideraciones:
- Usar dataclasses con frozen=True para inmutabilidad
- Usar slots=True para mejor uso de memoria
- Usar Decimal para valores monetarios y cuotas

TODO: Implementar en Fase 1.2
- OddsSnapshot: fixture_id, bookmaker_id, market_type_id, selection, line, price, updated_at
- ValueAlert: fixture_id, home_team, away_team, market_type, pick_*, sharp_*, arb_percent, value_tier
- ValueTier: RED (-1% a -0.5%), ORANGE (-0.5% a 1.5%), YELLOW (1.5% a 4%), GREEN (>4%)
"""

# Dependencias:
# - dataclasses
# - decimal.Decimal
# - datetime
# - enum.Enum
