from gettext import Catalog

import requests
from django.conf import settings
from django.db.models.signals import post_save
from django.dispatch import receiver
from catalog.models import Product # или откуда импортировать твою модель заказа


@receiver(post_save, sender=Catalog)
def notify_telegram_new_order(sender, instance, created, **kwargs):
    if created:
        products_list = ", ".join([p.name for p in instance.products.all()])  # список продуктов
        message = f"📦 Новый заказ!\nПродукты: {products_list}\nID заказа: {instance.id}"

        # сразу отправляем в Telegram
        token = settings.TELEGRAM_BOT_TOKEN
        chat_id = settings.TELEGRAM_CHAT_ID
        url = f"https://api.telegram.org/bot{token}/sendMessage"
        payload = {"chat_id": chat_id, "text": message}
        try:
            requests.post(url, data=payload)
        except Exception as e:
            print("Ошибка отправки Telegram-сообщения:", e)
