# Scrapers - Arquitectura Extensible Multi-Bookmaker

"""
Web scrapers con Playwright async.

ARQUITECTURA EXTENSIBLE:
Cada bookie soft se implementa como un scraper separado que hereda de BaseScraper.
Para añadir un nuevo bookie, crear un nuevo archivo con la clase del scraper.

Componentes:
- base.py: Clase base abstracta (configuración común, anti-detection)
- versus.py: Scraper Versus.es (implementación inicial)
- Futuro: bet365.py, williamhill.py, etc.

Patrón:
1. Crear clase que herede de BaseScraper
2. Implementar método scrape() específico del bookie
3. Añadir parsers para el DOM del bookie
4. Registrar selectores CSS/XPath
"""
