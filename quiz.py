import json
from telebot import TeleBot
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

class QuizHandler:
    def __init__(self, bot: TeleBot):
        self.bot = bot
        self.user_progress = {}
        
        with open('questions.json', 'r', encoding='utf-8') as f:
            self.questions = json.load(f)['questions']

    def start_quiz(self, message):
        """Начинает викторину для пользователя"""
        chat_id = message.chat.id
        self.user_progress[chat_id] = {
            'answers': [],
            'current_question': 0
        }
        self.send_question(chat_id)

    def send_question(self, chat_id):
        """Отправляет текущий вопрос пользователю"""
        progress = self.user_progress[chat_id]
        question_idx = progress['current_question']
        
        if question_idx >= len(self.questions):
            self.finish_quiz(chat_id)
            return
            
        question = self.questions[question_idx]
        markup = InlineKeyboardMarkup()
        
        for i, option in enumerate(question['options']):
            markup.add(InlineKeyboardButton(
                option['text'], 
                callback_data=f"quiz_answer:{question_idx}:{i}"
            ))
        
        # Добавляем прогресс-бар
        progress_text = f"*Вопрос {question_idx + 1}/{len(self.questions)}*"
        
        self.bot.send_message(
            chat_id,
            f"{progress_text}\n\n{question['text']}",
            reply_markup=markup,
            parse_mode='Markdown'
        )

    def handle_answer(self, call):
        """Обрабатывает ответ пользователя"""
        chat_id = call.message.chat.id
        if chat_id not in self.user_progress:
            return
            
        _, question_idx, answer_idx = call.data.split(':')
        question_idx = int(question_idx)
        answer_idx = int(answer_idx)
        
        # Сохраняем ответ
        self.user_progress[chat_id]['answers'].append(answer_idx)
        self.user_progress[chat_id]['current_question'] += 1
        
        # Удаляем старое сообщение с вопросом
        self.bot.delete_message(chat_id, call.message.message_id)
        
        # Отправляем следующий вопрос
        self.send_question(chat_id)

    def finish_quiz(self, chat_id):
        """Завершает викторину и показывает результат"""
        from score import QuizScorer
        
        progress = self.user_progress[chat_id]
        scorer = QuizScorer()
        
        # Определяем животное
        animal_key = scorer.calculate_result(progress['answers'])
        animal_info = scorer.get_animal_info(animal_key)
        
        # Формируем результат
        result_text = f"""
*🎉 Поздравляем! Твое тотемное животное — {animal_info['name']}!* 🎉

*{animal_info['description']}*

*Интересные факты:*
{chr(10).join('• ' + fact for fact in animal_info['facts'])}
        """
        
        # Клавиатура с действиями после викторины
        from telebot.types import ReplyKeyboardMarkup, KeyboardButton
        markup = ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(KeyboardButton("📞 Связаться о опеке"))
        markup.add(KeyboardButton("🔄 Пройти ещё раз"))
        markup.add(KeyboardButton("📱 Поделиться результатом"))
        
        # Отправляем фото животного
        try:
            photo_path = f"/animal_photos/{animal_info['photo']}"
            with open(photo_path, 'rb') as photo:
                self.bot.send_photo(
                    chat_id,
                    photo,
                    caption=result_text,
                    reply_markup=markup,
                    parse_mode='Markdown'
                )
        except FileNotFoundError:
            self.bot.send_message(
                chat_id,
                result_text,
                reply_markup=markup,
                parse_mode='Markdown'
            )
        
        # Очищаем прогресс
        del self.user_progress[chat_id]

def setup_quiz_handlers(bot: TeleBot):
    quiz_handler = QuizHandler(bot)
    
    @bot.message_handler(func=lambda message: message.text == "🎯 Начать викторину")
    def handle_quiz_start(message):
        quiz_handler.start_quiz(message)
    
    @bot.callback_query_handler(func=lambda call: call.data.startswith('quiz_answer:'))
    def handle_quiz_answer(call):
        quiz_handler.handle_answer(call)