"""
Entry point principal de la aplicación.

Este módulo orquesta todo el sistema:
1. Inicializa conexiones (PostgreSQL, Redis)
2. Inicia el scraper de Versus
3. Ejecuta el loop principal:
   - Scrape Versus
   - Detecta cambios
   - Fetch sharps si hay budget
   - Detecta valor
   - Deduplica
   - Envía alertas

TODO: Implementar en Fase 6.3
- Inicialización ordenada de servicios
- Loop principal con manejo de errores
- Shutdown graceful con signals
"""

# Dependencias:
# - src.config.settings
# - src.infrastructure.database.connection
# - src.infrastructure.redis.client
# - src.infrastructure.scrapers.versus
# - src.infrastructure.api_clients.rapidapi_odds
# - src.infrastructure.notifications.telegram
# - src.core.value_detector
# - src.core.deduplicator
