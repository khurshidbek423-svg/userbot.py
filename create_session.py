from telethon import TelegramClient
from telethon.sessions import StringSession

api_id = int(input("API_ID:37543024"))
api_hash = input("API_HASH:f2d08efbe13188958338cda784899b7d")

with TelegramClient(StringSession(), api_id, api_hash) as client:
    print("PASTE THIS AS SESSION ENV VAR:")
    print(client.session.save())
