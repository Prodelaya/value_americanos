"""
Health checks del sistema.

Checks requeridos:
- PostgreSQL: conexión activa
- Redis: conexión activa
- Versus scraper: último scrape exitoso < 30 seg
- RapidAPI: último request exitoso (si aplica)

Funciones:
- check_postgres() -> HealthStatus
- check_redis() -> HealthStatus
- check_scraper() -> HealthStatus
- check_api() -> HealthStatus
- get_health() -> dict (todos los checks)

HealthStatus:
- healthy: bool
- last_check: datetime
- details: str | None

Endpoint recomendado:
- GET /health → JSON con estado de todos los servicios

TODO: Implementar en Fase 7.2
"""
