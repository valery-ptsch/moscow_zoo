from telebot import TeleBot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton


def setup_results_handlers(bot: TeleBot):
    
    @bot.message_handler(func=lambda message: message.text == "📞 Связаться о опеке")
    def handle_contact_request(message):
        contact_text = """
*📞 Связь с куратором программы опеки*

Мы готовы ответить на все ваши вопросы!

*Контактная информация:*
📧 Email: opеka@moscowzoo.ru  
📱 Телефон: +7 (495) 255-57-63
🕒 Время работы: 10:00-18:00

*Что обсудим:*
• Подробности программы опеки
• Подбор подходящего животного
• Оформление документов
• Ответы на ваши вопросы

*Также вы можете:*
1. Посетить нас лично в администрации зоопарка
2. Написать в WhatsApp по указанному номеру
3. Заполнить заявку на сайте moscowzoo.ru

*Ждем вашего обращения!* 🐾
        """
        
        markup = ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(KeyboardButton("🔄 Пройти ещё раз"))
        markup.add(KeyboardButton("🏠 В начало"))
        
        bot.send_message(
            message.chat.id,
            contact_text,
            reply_markup=markup,
            parse_mode='Markdown'
        )
    
    @bot.message_handler(func=lambda message: message.text == "🔄 Пройти ещё раз")
    def handle_restart(message):
        from quiz import QuizHandler
        quiz_handler = QuizHandler(bot)
        quiz_handler.start_quiz(message)
    
    @bot.message_handler(func=lambda message: message.text == "🏠 В начало")
    def handle_back_to_start(message):
        from start import send_welcome
        send_welcome(message, bot)

    @bot.message_handler(func=lambda message: message.text == "📱 Поделиться результатом")
    def handle_share_result(message):
        share_text = """
*Поделись своим тотемным животным!* 🦁

Расскажи друзьям о своем тотемном животном и пригласи их найти своих!

*Текст для публикации:*
«Я прошел викторину Московского зоопарка и узнал, что мое тотемное животное — [животное]! 🐾

А какое твое? Пройди викторину по ссылке: t.me/YourBotName»

*Не забудь упомянуть:*
@moscowzoo - официальная страница зоопарка
#МосковскийЗоопарк #ОпекаЖивотных #ТотемноеЖивотное
        """
        
        bot.send_message(
            message.chat.id,
            share_text,
            parse_mode='Markdown'
        )
