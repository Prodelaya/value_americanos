"""
Repositorio de Value Alerts.

Clase: ValueAlertRepository

Operaciones:
- insert(alert: ValueAlert) -> int (id)
- get_recent(hours=24) -> list[ValueAlert]
- get_by_fixture(fixture_id) -> list[ValueAlert]
- get_by_date_range(start, end) -> list[ValueAlert]

Consideraciones:
- Guardar todos los campos del ValueAlert
- Incluir home_team, away_team para mensajes
- Índices en fixture_id y created_at

TODO: Implementar en Fase 1.4
"""

# Dependencias:
# - src.infrastructure.database.connection.DatabasePool
# - src.core.models.ValueAlert
