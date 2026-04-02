import datetime
import math
from telegram import Update, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from tools import generate_keyboard
from database import update_read, fetch_num_read, fetch_num_not_read, fetch_num_all, fetch_first_date
END_DATE = '2026-05-15'

async def start(update:Update, context:ContextTypes.DEFAULT_TYPE):
    reply_markup = InlineKeyboardMarkup(generate_keyboard())
    await update.message.reply_text(text= 'choose which sections are done today', reply_markup=reply_markup)

async def statistic(update:Update, context:ContextTypes.DEFAULT_TYPE):
    current_date = datetime.datetime.now()
    end_date = datetime.datetime.strptime(END_DATE, '%Y-%m-%d')
    remain_days = end_date - current_date
    used_days = current_date - fetch_first_date()
    print('used days: ', used_days)
    print('current date: ', current_date)
    print('first data: ', fetch_first_date())
    all_days = end_date - fetch_first_date()

    await update.message.reply_text(text=f'{fetch_num_read() * 100 // fetch_num_all()}% passed\n'
                                       f'{used_days.days * 100 // all_days.days}% days used\n'
                                       f'take {math.ceil(fetch_num_not_read() / remain_days.days)} sections each day, so course finish at\n '
                                       f'8 جوزا')

async def inline_button_handler(update:Update, context:ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data.isdigit():
        update_read(int(data))
        current_date = datetime.datetime.now()
        end_date = datetime.datetime.strptime(END_DATE, '%Y-%m-%d')
        remain_days = end_date - current_date
        used_days = current_date - fetch_first_date()
        print('used days: ', used_days)
        print('current date: ', current_date)
        print('first data: ', fetch_first_date())
        all_days = end_date - fetch_first_date()

        await query.edit_message_text(text=f'{fetch_num_read() * 100 // fetch_num_all()}% passed\n'
                                             f'{used_days.days * 100 / all_days.days}% days used\n'
                                             f'take {math.ceil(fetch_num_not_read() / remain_days.days) } sections each day, so course finish at\n '
                                             f'8 جوزا')




