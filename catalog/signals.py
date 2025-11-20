import requests
from django.conf import settings

def send_telegram_message(message: str):
    """
    Отправляет сообщение в Telegram боту
    """
    token = settings.TELEGRAM_BOT_TOKEN
    chat_id = settings.TELEGRAM_CHAT_ID
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {"chat_id": chat_id, "text": message}

    try:
        r = requests.post(url, data=payload)
        r.raise_for_status()
    except Exception as e:
        print("Ошибка отправки Telegram-сообщения:", e)
