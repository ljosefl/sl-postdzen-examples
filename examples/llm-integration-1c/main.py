# Импорт библиотек
import logging
from llm_agent import LlmAgent

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Создание экземпляра агента LLM
llm_agent = LlmAgent()

def analyze_logs(log_file_path):
    """
    Функция для анализа логов с помощью LLM
    """
    try:
        # Чтение логов из файла
        with open(log_file_path, 'r') as file:
            logs = file.read()
        
        # Анализ логов с помощью LLM
        analysis = llm_agent.analyze_logs(logs)
        
        # Вывод результатов анализа
        logging.info(f"Результат анализа: {analysis}")
    except Exception as e:
        logging.error(f"Ошибка при анализе логов: {e}")

if __name__ == "__main__":
    # Путь к файлу с логами
    log_file_path = 'app_logs.txt'
    
    # Запуск анализа логов
    analyze_logs(log_file_path)