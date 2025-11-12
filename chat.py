import telebot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

# Вставь свой токен от BotFather
TOKEN = '8580538687:AAHxDsPh_LwvGd-c8uxfZQLRebP6krNi8Sw'
bot = telebot.TeleBot(TOKEN)

# Обработчик команды /start
@bot.message_handler(commands=['start'])
def send_welcome(message):
    markup = InlineKeyboardMarkup(row_width=2)  # 2 кнопки в ряду
    # Создаем кнопки с ссылками
    btn1 = InlineKeyboardButton("🔗 Тіркелу", url="https://forms.gle/4ZLngNYzFysp6Qvt5") 
    btn2 = InlineKeyboardButton("📋 Бағдарлама", url="https://read.bookcreator.com/1sVp75yNLnXVCD0jEf8ojtfJB812/jJaT0tlBSkep0c1vpdAvhw ")
    btn3 = InlineKeyboardButton("🗺 Карта", url="https://go.2gis.com/MGAvN") 
    btn4 = InlineKeyboardButton("💬 Пікір қалдыру", url="https://padlet.com/erkosha_911/odiplay-j4j0qgoa3qe9l2ah") 
    
    # Добавляем кнопки в разметку
    markup.add(btn1, btn2, btn3, btn4)
    
    # Отправляем сообщение с кнопками
    bot.send_message(message.chat.id, "Сәлеметсіз бе! 👋\nТөмендегі батырмаларды пайдаланып, қажетті бөлімге өтіңіз:", reply_markup=markup)

# Запуск бота
bot.polling(none_stop=True)

