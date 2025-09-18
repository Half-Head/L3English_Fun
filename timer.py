import telebot 
from TOKEN import TOKEN
import datetime
import threading
import time

bot = telebot.TeleBot(TOKEN)


def Timer(hours, minutes, chat_id):
    offset = datetime.timezone(datetime.timedelta(hours=3))
    target_minutes = int(hours) * 60 + int(minutes)

    now = datetime.datetime.now(offset)
    current_minutes = now.hour * 60 + now.minute
    left = target_minutes - current_minutes

    seconds = now.second

    time.sleep(60 - seconds)
    prev_left = 0

    # def run():
    while True:
            
            now = datetime.datetime.now(offset)
            current_minutes = now.hour * 60 + now.minute
            left = target_minutes - current_minutes

            if left <= 0:
                bot.send_message(chat_id, 'ВСЕ!! СВОБОДА!!! УРААААААААА')
                return
            
            if left <= 5:
                if  prev_left != left:
                    bot.send_message(chat_id, f'Осталось {left} минут')
                    prev_left = left

            if (left % 5 == 0) and (prev_left != left):
                bot.send_message(chat_id, f'Осталось {left} минут')
                prev_left = left


            

    # threading.Thread(target=run, daemon=True).start()


@bot.message_handler(content_types=['text'])
def get_text_messages(message):
    if message.text == '@L3Funbot help':
        bot.send_message(message.chat.id, 'Напиши "Таймер XX:XX", где XX:XX - время')

    elif message.text.startswith('@L3Funbot Таймер'):
        bot.send_message(message.chat.id, 'Таймер принят. Я сообщу сколько еще осталось потерпеть..')

        hours = message.text[17:19]
        minutes = message.text[20:]
        Timer(hours, minutes, message.chat.id)


bot.polling(none_stop=True, interval=0, timeout=20)