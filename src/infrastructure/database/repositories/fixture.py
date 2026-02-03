"""
Repositorio de Fixtures (partidos).

Clase: FixtureRepository

Operaciones:
- upsert_from_versus(event_id, home, away, start_time)
- upsert_from_rapidapi(rapidapi_id, home, away, start_time)
- link_versus_to_rapidapi(versus_id, rapidapi_id)
- get_active_fixtures(sport_id) -> list[Fixture]
- get_by_versus_id(event_id) -> Fixture | None
- get_by_rapidapi_id(fixture_id) -> Fixture | None

Consideraciones:
- Upsert con ON CONFLICT DO UPDATE
- Índices únicos en versus_event_id y rapidapi_fixture_id

TODO: Implementar en Fase 1.4
"""

# Dependencias:
# - src.infrastructure.database.connection.DatabasePool
