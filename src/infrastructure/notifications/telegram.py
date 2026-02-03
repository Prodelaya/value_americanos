"""
Notificador Telegram.

Clase: TelegramNotifier
- __init__(token, chat_id)
- send_alert(alert: ValueAlert) -> None
- send_message(text: str) -> None

Formato de alerta:
    🟠 VALUE DETECTADO
    
    🏀 Lakers vs Celtics
    📊 Total
    
    PICK: OVER 220.5 @ 1.99
    📍 Versus
    
    REF: Under @ 2.05 (Pinnacle)
    Arb%: +0.97%

Emojis por tier:
- 🔴 RED
- 🟠 ORANGE
- 🟡 YELLOW
- 🟢 GREEN

Consideraciones:
- Usar parse_mode="Markdown"
- Rate limit Telegram: 30 msg/segundo
- Reintentar en errores temporales
- Loggear cada mensaje enviado

TODO: Implementar en Fase 5.2, 5.3
"""

# Dependencias:
# - python-telegram-bot
# - src.core.models.ValueAlert
