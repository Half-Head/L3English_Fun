import telebot 
from TOKEN import TOKEN
import datetime
from time import sleep


bot = telebot.TeleBot(TOKEN)


def Timer(hours, minutes, id):
    offset = datetime.timezone(datetime.timedelta(hours=3))


    target_minutes = int(hours) * 60 + int(minutes)

    now = datetime.datetime.now(offset)
    current_minutes = now.hour * 60 + now.minute

    left = target_minutes - current_minutes

    bot.send_message(id, f'Осталось {left} минут')

    seconds = int(str(datetime.datetime.now(offset))[17:19])
    sleep(60-seconds)


    while left >= 0:

        now = datetime.datetime.now(offset)
        current_minutes = now.hour * 60 + now.minute

        left = target_minutes - current_minutes

        if left == 0:
            bot.send_message(id, 'ВСЕ!! СВОБОДА!!! УРААААААААА')
            return

        bot.send_message(id, f'Осталось {left} минут')
        
        if left > 5:
            sleep(5 * 60)
        
        elif left <= 5:
            sleep(60)

        
    
    


@bot.message_handler(content_types=['text'])
def get_text_messages(message):

    if message.text == '@L3Funbot help':
        bot.send_message(message.chat.id, 'Напиши "Таймер XX:XX", где XX:XX - время')

    if message.text[:16] == '@L3Funbot Таймер':
        bot.send_message(message.chat.id, 'Таймер принят. Я сообщу сколько еще осталось потерпеть..')

        hours = message.text[17:19]
        minutes = message.text[20:]

        Timer(hours, minutes, message.chat.id)
    


bot.polling(none_stop=True, interval=0, timeout=120)