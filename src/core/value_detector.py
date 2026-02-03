"""
Motor de detección de valor.

Funciones principales:
- calculate_arb_percent(sharp_price, soft_price) -> Decimal
- classify_tier(arb_percent) -> ValueTier
- detect_value(fixture_id, odds_repo, threshold) -> list[ValueAlert]

Fórmula de Arb%:
    Comparar: SHARP (lado A) vs SOFT (lado B contrario)
    Ejemplo: Sharp Under @2.05 vs Soft Over @1.99
    
    Arb% = (1 - 1/sharp_price - 1/soft_price) × 100
         = (1 - 1/2.05 - 1/1.99) × 100
         = (1 - 0.4878 - 0.5025) × 100
         = +0.97%

Mapeo de lados contrarios:
    home <-> away
    over <-> under

TODO: Implementar en Fase 4
- Función de cálculo con Decimal para precisión
- Clasificación por tier según rangos definidos
- Detector que compara sharps vs softs en lados contrarios
"""

# Dependencias:
# - decimal.Decimal
# - src.core.models.ValueTier, ValueAlert
