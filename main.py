import sys
import asyncio
import telegram
from telegram import Bot
from dotenv import load_dotenv
import os
import gui

async def send_to_telegram(BOT_TOKEN, CHAT_ID, file=None):
    bot = Bot(BOT_TOKEN)
    
    try:
        async with bot:
            await bot.sendMessage(CHAT_ID, "Hello bro")
            # await bot.send_document(CHAT_ID, file)
    except telegram.error.InvalidToken:
            gui.incorrect_credentials()
            gui.credentials_input_window()

async def send_quick_msg(BOT_TOKEN, CHAT_ID, msg):
    bot = Bot(token=BOT_TOKEN)

    async with bot:
        await bot.sendMessage(CHAT_ID, msg)

async def main():

    load_dotenv()

    # BOT_TOKEN, CHAT_ID = gui.get_credentials()
    BOT_TOKEN = os.getenv("BOT_TOKEN")
    CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
    
    if len(sys.argv) > 1:

        if sys.argv[1] == '--ut':
            gui.credentials_input_window()
            return
        
        elif sys.argv[1] == "--qm":
            message2 = gui.quick_msg_win()
            await send_quick_msg(BOT_TOKEN, CHAT_ID, message2)
            return
        
        else:
            await send_to_telegram(BOT_TOKEN=BOT_TOKEN, CHAT_ID=CHAT_ID)


if __name__ == '__main__':
    asyncio.run(main())
