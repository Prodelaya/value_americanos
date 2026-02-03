"""
Configuración centralizada de la aplicación.

Usa Pydantic Settings para:
- Cargar variables desde .env
- Validación de tipos automática
- Valores por defecto
- Fallar rápido si faltan variables críticas

Variables de configuración:
- DATABASE_URL: Conexión PostgreSQL
- REDIS_URL: Conexión Redis
- RAPIDAPI_KEY: API key de RapidAPI
- RAPIDAPI_HOST: Host de la API (odds-api1.p.rapidapi.com)
- TELEGRAM_BOT_TOKEN: Token del bot
- TELEGRAM_CHAT_ID: ID del chat para alertas
- VERSUS_POLLING_INTERVAL: Intervalo de scraping (default: 2.0s)
- SHARP_POLLING_INTERVAL: Intervalo para sharps (default: 5.0s)
- ARB_THRESHOLD: Umbral mínimo de Arb% (default: -1.0)
- ENVIRONMENT: development | production
- LOG_LEVEL: DEBUG | INFO | WARNING | ERROR

TODO: Implementar en Fase 0.2
- Clase Settings con Pydantic Settings
- Singleton de settings global
"""

# Dependencias:
# - pydantic-settings
