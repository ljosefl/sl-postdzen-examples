# Оценка производительности модели ИИ в диалоговых сценариях
from transformers import pipeline

# Инициализация модели
model = pipeline("conversational", model="microsoft/DialoGPT-medium")

# Функция для проведения теста
def test_conversational_agent(model, user_input):
    """
    Функция для проведения теста диалоговой модели ИИ
    """
    response = model(user_input)
    return response

# Пример диалога
user_input = "Какая погода сегодня?"
response = test_conversational_agent(model, user_input)
print(f"Пользователь: {user_input}")
print(f"Модель: {response}")