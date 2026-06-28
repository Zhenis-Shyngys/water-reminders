import telebot
import time
import threading

bot = telebot.TeleBot('8522970224:AAEsmim9-TrE2dnN1blxTzKP4hLkW0kuQKc')
BOT_TOKEN = '7a9dff59437bd49c15bb6290'

user_data = {}

DAILY_GOAL = 2000


@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "Привет! Я бот для напоминания о воде.\n\n"
        "Команды:\n"
        "/setreminder 2 — напоминание каждые 2 часа\n"
        "/drank 300 — добавить выпитую воду\n"
        "/status — проверить прогресс"
    )


@bot.message_handler(commands=['setreminder'])
def set_reminder(message):
    try:
        hours = int(message.text.split()[1])

        user_data[message.chat.id] = {
            "interval": hours,
            "water": 0
        }

        bot.send_message(
            message.chat.id,
            f"Напоминание установлено каждые {hours} час(а)."
        )

    except:
        bot.send_message(
            message.chat.id,
            "Используй: /setreminder 2"
        )


@bot.message_handler(commands=['drank'])
def drank_water(message):
    try:
        amount = int(message.text.split()[1])

        if message.chat.id not in user_data:
            user_data[message.chat.id] = {
                "interval": 1,
                "water": 0
            }

        user_data[message.chat.id]["water"] += amount

        bot.send_message(
            message.chat.id,
            f"Добавлено {amount} мл воды."
        )

    except:
        bot.send_message(
            message.chat.id,
            "Используй: /drank 300"
        )


@bot.message_handler(commands=['status'])
def status(message):

    if message.chat.id not in user_data:
        user_data[message.chat.id] = {
            "interval": 1,
            "water": 0
        }

    drank = user_data[message.chat.id]["water"]
    left = DAILY_GOAL - drank

    if left <= 0:
        bot.send_message(
            message.chat.id,
            "Ты выпил достаточно воды сегодня!"
        )
    else:
        bot.send_message(
            message.chat.id,
            f"Тебе осталось выпить {left} мл воды."
        )


def reminder_loop():
    while True:

        for chat_id in user_data:

            interval = user_data[chat_id]["interval"]

            bot.send_message(
                chat_id,
                "Не забывай пить воду! Выпей стакан воды."
            )

            time.sleep(interval * 3600)

        time.sleep(1)


thread = threading.Thread(target=reminder_loop)
thread.start()

bot.infinity_polling()
