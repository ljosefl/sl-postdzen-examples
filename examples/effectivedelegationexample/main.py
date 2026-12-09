import requests

# Функция для анализа кода с использованием ИИ-агента
def analyze_code(code_snippet):
    # Анализ и подготовка: отправка кода на анализ
    response = requests.post("http://localhost:5000/analyze", json={"code": code_snippet})
    if response.status_code != 200:
        raise Exception("Failed to analyze code")
    return response.json()

# Функция для получения рекомендаций по улучшению кода
def get_recommendations(code_snippet):
    # Точные инструкции: запрос на получение рекомендаций по улучшению кода
    response = requests.post("http://localhost:5000/recommendations", json={"code": code_snippet})
    if response.status_code != 200:
        raise Exception("Failed to get recommendations")
    return response.json()

# Функция для проверки качества кода после улучшений
def check_code_quality(code_snippet):
    # Проверка и корректировки: проверка качества кода после улучшений
    response = requests.post("http://localhost:5000/check_quality", json={"code": code_snippet})
    if response.status_code != 200:
        raise Exception("Failed to check code quality")
    return response.json()

if __name__ == "__main__":
    # Пример кода для анализа
    code_snippet = "def example_function():\n    print('Hello, world!')"

    # Анализ кода
    print("Анализ кода:")
    analysis_result = analyze_code(code_snippet)
    print(analysis_result)

    # Получение рекомендаций по улучшению кода
    print("\nПолучение рекомендаций:")
    recommendations = get_recommendations(code_snippet)
    print(recommendations)

    # Улучшение кода на основе рекомендаций
    improved_code_snippet = "def example_function():\n    print('Hello, world!')\n    return True"

    # Проверка качества улучшенного кода
    print("\nПроверка качества кода после улучшений:")
    quality_check = check_code_quality(improved_code_snippet)
    print(quality_check)