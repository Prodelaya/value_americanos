# Core - Lógica de Negocio

"""
Paquete core contiene la lógica de negocio pura.

Sin dependencias de infraestructura (DB, Redis, HTTP).
Solo lógica de dominio y entidades.

Módulos:
- models.py: Entidades de dominio (OddsSnapshot, ValueAlert, etc.)
- value_detector.py: Cálculo de Arb% y detección de valor
- deduplicator.py: Lógica de deduplicación de alertas
"""
