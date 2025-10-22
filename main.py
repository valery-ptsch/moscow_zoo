import telebot
from config import BOT_TOKEN
from start import setup_start_handlers
from quiz import setup_quiz_handlers
from result import setup_results_handlers

def main():
    bot = telebot.TeleBot(BOT_TOKEN)
    
    # Настройка обработчиков
    setup_start_handlers(bot)
    setup_quiz_handlers(bot)
    setup_results_handlers(bot)
    
    # Обработчик для любых других сообщений
    @bot.message_handler(func=lambda message: True)
    def handle_other_messages(message):
        bot.reply_to(message, "Используйте кнопки меню для навигации 🗺️")
    
    print("Бот запущен...")
    bot.polling(none_stop=True)

if __name__ == "__main__":
    main()