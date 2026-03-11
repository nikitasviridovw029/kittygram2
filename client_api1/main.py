# /client_api/main.py

from pyrogram import Client

api_id = 39477996
api_hash = 'e78884f2840069fbf6f624f6085f47af'

# Создаём программный клиент, передаём в него
# имя сессии и данные для аутентификации в Client API
app = Client('my_account', api_id, api_hash)

app.start()
# Отправляем сообщение
# Первый параметр — это id чата (тип int) или имя получателя (тип str).
# Зарезервированное слово 'me' означает собственный аккаунт отправителя.
app.send_message('dianamtxt', 'да да')
app.stop()