"""
Repositorio de Odds (cuotas).

Clase: OddsRepository

Operaciones:
- upsert_live(fixture_id, bookmaker_id, market_type_id, selection, line, price)
- bulk_upsert(odds_list) -> int (rows affected)
- get_for_comparison(fixture_id, market_type_id) -> list[OddsSnapshot]
- mark_suspended(fixture_id, bookmaker_id, market_type_id, selection)

Consideraciones:
- Solo actualizar si precio cambió (evitar writes innecesarios)
- Constraint único: (fixture_id, bookmaker_id, market_type_id, selection)
- Retornar tanto soft como sharps para comparación

TODO: Implementar en Fase 1.4
"""

# Dependencias:
# - src.infrastructure.database.connection.DatabasePool
# - src.core.models.OddsSnapshot
