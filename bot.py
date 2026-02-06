import os
import random
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import Application, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = os.getenv(8370172839:AAFmP2SKvufvDegLKZXwZuczf-jkzNigyKA)

HERO = {
    "name": "Тарас Бульба",
    "info": "Тарас Бульба — герой повести Н. В. Гоголя. Казак, для которого честь и товарищество выше семьи.",
    "character": "Суровый, решительный, фанатично преданный казачеству.",
    "quotes": [
        "Нет уз святее товарищества!",
        "Я тебя породил — я тебя и убью.",
        "Терпи, казак, атаманом будешь!"
    ]
}

keyboard = ReplyKeyboardMarkup(
    [["Кто это?"], ["Характер"], ["Цитата"]],
    resize_keyboard=True
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        f"Привет! Я бот про литературного героя 📚\nСегодня — {HERO['name']}",
        reply_markup=keyboard
    )

async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text == "Кто это?":
        await update.message.reply_text(HERO["info"])
    elif text == "Характер":
        await update.message.reply_text(HERO["character"])
    elif text == "Цитата":
        await update.message.reply_text(random.choice(HERO["quotes"]))
    else:
        await update.message.reply_text("Нажми кнопку 👇")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle))
    app.run_polling()

if __name__ == "__main__":
    main()
