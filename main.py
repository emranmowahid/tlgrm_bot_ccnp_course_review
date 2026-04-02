import asyncio
from datetime import time

from telegram import InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes
from commands import start, inline_button_handler, statistic
from tokens import TOKEN
from tools import generate_keyboard

async def daily_message(context: ContextTypes.DEFAULT_TYPE):
    reply_markup = InlineKeyboardMarkup(generate_keyboard())
    await context.bot.send_message(chat_id=8456430450, text="Which section you passed today! 🌞", reply_markup=reply_markup)


def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler('start', start))
    app.add_handler(CommandHandler('statistic', statistic))
    app.add_handler(CallbackQueryHandler(inline_button_handler))
    job_queue = app.job_queue
    job_queue.run_daily(daily_message, time(hour=1, minute=0))
    app.run_polling()

main()


