# Модуль для работы с LLM
class LlmAgent:
    def analyze_logs(self, logs):
        """
        Метод для анализа логов с помощью LLM
        """
        # Пример анализа: ищем ошибки в логах
        errors = [line for line in logs.split('\n') if 'ERROR' in line]
        
        # Возвращаем результаты анализа
        return f"Найдено {len(errors)} ошибок в логах"