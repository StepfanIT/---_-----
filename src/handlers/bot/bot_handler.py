from _init_ import *

bot_router = Router()

@bot_router.message(F.text.lower() == "/start")
async def start_command(msg: Message):
    await msg.answer("Привіт! це Раб Божий!")
