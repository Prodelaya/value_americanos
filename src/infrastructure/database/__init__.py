# Database - PostgreSQL

"""
Módulo de base de datos PostgreSQL.

Componentes:
- connection.py: Pool de conexiones async (asyncpg)
- repositories/: Repositorios por entidad

Características:
- Pool de conexiones con min=5, max=20
- Context manager para adquisición segura
- Reconnect automático
"""
