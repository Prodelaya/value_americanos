"""
Tests unitarios para el motor de detección de valor.

Tests a implementar:
- test_calculate_arb_percent_positive: Arb% > 0
- test_calculate_arb_percent_negative: Arb% < 0
- test_calculate_arb_percent_zero: Arb% = 0
- test_classify_tier_red: -1% a -0.5%
- test_classify_tier_orange: -0.5% a 1.5%
- test_classify_tier_yellow: 1.5% a 4%
- test_classify_tier_green: > 4%
- test_detect_value_opposite_selections: home vs away
- test_detect_value_same_line_required: no match si línea diferente
- test_detect_value_threshold: solo retorna >= threshold

Ejemplo de cálculo:
    Sharp Under @2.05 vs Soft Over @1.99
    Arb% = (1 - 1/2.05 - 1/1.99) × 100
         = (1 - 0.4878 - 0.5025) × 100
         = +0.97%
"""
