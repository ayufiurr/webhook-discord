# coded by fiurr - простой бот для Discord через вебхук

import requests

WEBHOOK_URL = "webhook"

# отправить простое сообщение
def send_msg(text):
    data = {"content": text}
    response = requests.post(WEBHOOK_URL, json=data)
    print(" сообщение отправлено" if response.status_code == 204 else f" ошибка: {response.status_code}")

# Пример использования
send_msg("привет! ")
