import json
from collections import Counter

class QuizScorer:
    def __init__(self):
        with open('questions.json', 'r', encoding='utf-8') as f:
            self.questions = json.load(f)['questions']
        
        with open('animals.json', 'r', encoding='utf-8') as f:
            self.animals = json.load(f)

    def calculate_result(self, answers):
        """Рассчитывает результат на основе ответов"""
        animal_scores = Counter()
        
        for question_idx, answer_idx in enumerate(answers):
            if question_idx < len(self.questions):
                question = self.questions[question_idx]
                if answer_idx < len(question['options']):
                    animals = question['options'][answer_idx]['animals']
                    for animal in animals:
                        animal_scores[animal] += 1
        
        if not animal_scores:
            return "аксолотль"  # дефолтный результат
        
        # Возвращаем животное с максимальным счетом
        return animal_scores.most_common(1)[0][0]

    def get_animal_info(self, animal_key):
        """Возвращает информацию о животном"""
        return self.animals.get(animal_key, self.animals["аксолотль"])