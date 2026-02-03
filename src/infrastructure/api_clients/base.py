"""
Cliente HTTP base con rate limiting.

Clase: BaseAPIClient
- __init__(base_url, headers, rate_limit=1.0)
- _request(method, endpoint, **kwargs) -> dict

Características:
- Semáforo para controlar concurrencia
- Rate limiting basado en tiempo entre requests
- Usa httpx para mejor rendimiento
- Logging de requests/responses

Consideraciones:
- httpx es más rápido que aiohttp
- Implementar circuit breaker para errores consecutivos
- Timeout configurable

TODO: Implementar en Fase 3.1
"""

# Dependencias:
# - httpx
# - asyncio.Semaphore
