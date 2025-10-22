from telebot import TeleBot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def send_welcome(message, bot: TeleBot):
    welcome_text = """
🐾 *Добро пожаловать в Московский зоопарк!* 🐾

Я помогу тебе найти твое тотемное животное и расскажу о программе опеки!

*Что такое опека?*
Это твой шанс стать настоящим другом и покровителем одного из наших питомцев. Ты сможешь:
• Поддерживать содержание своего подопечного
• Получать эксклюзивные новости о нем
• Посещать зоопарк в особом статусе
• Получить памятный сертификат

*Как это работает:*
1. Пройди викторину - узнай свое тотемное животное
2. Узнай о программе опеки подробнее  
3. Свяжись с нами для консультации

*Начнем наше путешествие?* 🦁
        """

    markup = ReplyKeyboardMarkup(resize_keyboard=True)
    markup.add(KeyboardButton("🎯 Начать викторину"))
    markup.add(KeyboardButton("ℹ️ Узнать о программе"))

    bot.send_message(
        message.chat.id,
        welcome_text,
        reply_markup=markup,
        parse_mode='Markdown'
    )


def setup_start_handlers(bot: TeleBot):
    
    @bot.message_handler(commands=['start', 'help'])
    def start_handler(message):
        send_welcome(message,bot)
    @bot.message_handler(func=lambda message: message.text == "ℹ️ Узнать о программе")
    def show_program_info(message):
        program_text = """
*📋 Программа опеки животных*

*Что дает опека:*
🎁 *Именной сертификат* опекуна
📸 *Фото и видео* твоего подопечного
📊 *Регулярные отчеты* о состоянии животного
🎫 *Бесплатное посещение* зоопарка
🏷️ *Табличка* с твоим именем у вольера

*Как стать опекуном:*
1. Выбери животное (мы поможем!)
2. Определи срок и сумму опеки  
3. Заключи договор с зоопарком
4. Получи сертификат и привилегии

*Готов найти своего питомца?* 🐾
        """
        
        markup = ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(KeyboardButton("🎯 Начать викторину"))
        markup.add(KeyboardButton("📞 Связаться с куратором"))
        
        bot.send_message(
            message.chat.id,
            program_text,
            reply_markup=markup,
            parse_mode='Markdown'
        )