"""
Scraper base abstracto.

Clase: BaseScraper (ABC)
- __init__(headless=True)
- start() -> None (inicializa Playwright y browser)
- stop() -> None (cierra browser y Playwright)
- scrape() -> list[dict] (abstracto)

Características:
- Gestión de ciclo de vida del browser
- Configuración común de anti-detection
- Manejo de errores común

Anti-detection config:
- User-Agent realista de Windows/Chrome
- Viewport: 1920x1080
- Locale: es-ES

EXTENSIBILIDAD:
Este scraper base está diseñado para soportar múltiples bookmakers.
Para añadir un nuevo bookie, crear una clase que herede de BaseScraper.

Implementaciones planificadas:
- VersusScraper (implementación inicial)
- Futuro: Bet365Scraper, WilliamHillScraper, etc.

TODO: Implementar en Fase 2.1
"""

# Dependencias:
# - playwright.async_api
# - abc.ABC, abstractmethod
