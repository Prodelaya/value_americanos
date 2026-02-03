"""
Runner de migraciones SQL.

Uso:
    python scripts/migrate.py

Funcionalidad:
1. Lee archivos .sql de scripts/migrations/ en orden
2. Ejecuta cada migración en una transacción
3. Registra migraciones ejecutadas en tabla _migrations
4. No re-ejecuta migraciones ya aplicadas

Estructura de migrations/:
    001_initial_schema.sql
    002_add_indexes.sql
    003_partitions.sql
    ...

TODO: Implementar en Fase 1.1
"""

# Dependencias:
# - asyncpg
# - src.config
