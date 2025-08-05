# signal_parser.py — Telegram ➜ FastAPI forwarder (Replit)
import asyncio
import aiohttp
from telethon import TelegramClient, events
from telethon.network.connection.tcpabridged import ConnectionTcpAbridged

# --- Конфигурация ---
API_ID = 24374217
API_HASH = '23313388175fa8d5a85fd748949deee2'
TARGET_CHAT = -4850695146
SERVER_URL = "http://0.0.0.0:8080/signal"

# --- Инициализация TelegramClient ---
client = TelegramClient(
    "signal_session",
    API_ID,
    API_HASH,
    connection=ConnectionTcpAbridged,
    request_retries=5
)

# --- Обработка новых сообщений ---
@client.on(events.NewMessage(chats=TARGET_CHAT))
async def handler(event):
    msg = event.raw_text.strip()
    if "ORDER_TYPE=" not in msg:
        return
    print("📥 TG Signal:\n", msg)

    async with aiohttp.ClientSession() as sess:
        try:
            async with sess.post(SERVER_URL, data=msg.encode()) as resp:
                if resp.status == 200:
                    print("✅ Sent to FastAPI")
                else:
                    print(f"❌ Server error: {resp.status}")
        except Exception as e:
            print("❌ HTTP send failed:", e)

# --- Основной запуск ---
def main():
    print("🚀 Telegram ➜ FastAPI forwarder started…")
    client.run_until_disconnected()

if __name__ == "__main__":
    client.start()
    main()
