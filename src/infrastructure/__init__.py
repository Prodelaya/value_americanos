# Infrastructure - Adaptadores Externos

"""
Paquete infrastructure contiene todos los adaptadores externos.

Submódulos:
- database/: PostgreSQL (asyncpg)
- redis/: Redis async
- scrapers/: Web scrapers (Playwright)
- api_clients/: Clientes HTTP (RapidAPI)
- notifications/: Notificaciones (Telegram)

Principio: Toda la comunicación con sistemas externos está aquí.
El core no tiene dependencias de infraestructura.
"""
