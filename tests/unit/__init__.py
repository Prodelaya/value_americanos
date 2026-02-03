# Unit Tests

"""
Tests unitarios - sin dependencias externas.

Tests requeridos:
- test_value_detector.py: Cálculo de Arb%, clasificación por tier
- test_deduplicator.py: Generación de keys, lógica de dedup (mock Redis)
- test_parsers.py: Parsing de respuestas Versus y RapidAPI

Principios:
- Rápidos (< 1 segundo)
- Aislados (sin I/O)
- Determinísticos
"""
