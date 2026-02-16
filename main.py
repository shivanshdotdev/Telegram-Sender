import sys
import asyncio
import telegram
from telegram import Bot
from settings import input_window, get_credentials, incorrect_credentials

async def send_to_telegram(BOT_TOKEN, CHAT_ID, file=None):
    bot = Bot(BOT_TOKEN)
    
    try:
        async with bot:
            await bot.sendMessage(CHAT_ID, "Hello bro")
            # await bot.send_document(CHAT_ID, file)
    except telegram.error.InvalidToken:
            incorrect_credentials()
            input_window()

async def main():

    BOT_TOKEN, CHAT_ID = get_credentials()
    
    if len(sys.argv) > 1:
        if sys.argv[1] == '--settings':
            input_window()
    else:
        await send_to_telegram(BOT_TOKEN=BOT_TOKEN, CHAT_ID=CHAT_ID)


if __name__ == '__main__':
    asyncio.run(main())