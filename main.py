import os
from dotenv import load_dotenv
from telethon import TelegramClient, events

# .env faylni yuklash
load_dotenv()

# .env dan o‘qish
API_ID = int(os.getenv("API_ID"))
API_HASH = os.getenv("API_HASH")
SOURCE_CHANNEL = int(os.getenv("SOURCE_CHANNEL"))
TARGET_CHANNEL = int(os.getenv("TARGET_CHANNEL"))

# Session fayl nomi (bir marta telefon raqamingizni kiritasiz, keyin saqlanadi)
SESSION_NAME = f"session_{API_ID}"

# Client yaratamiz
client = TelegramClient(SESSION_NAME, API_ID, API_HASH)

# Yangi xabarlar kelganda ishlaydi
@client.on(events.NewMessage(chats=SOURCE_CHANNEL))
async def handler(event):
    text = event.message.message
    new_text = ""

    if text:
        # Linkni almashtirish
        new_text = text.replace("@tbudget_bot", "@ubudget_bot")

        # Matn yuborish
        await client.send_message(TARGET_CHANNEL, new_text)

    # Agar media bo‘lsa (rasm, video va h.k.)
    if event.message.media:
        await client.send_file(
            TARGET_CHANNEL,
            event.message.media,
            caption=new_text if new_text else ""
        )

async def main():
    # Telefon raqamni faqat 1-marta kiritasiz
    await client.start()
    print("✅ Forwarder ishga tushdi... Kutyapti... - main.py:44")
    await client.run_until_disconnected()

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
