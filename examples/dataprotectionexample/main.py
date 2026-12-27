import requests
import logging

# Настройка логирования
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Функция для отправки уведомления об удалении данных
def send_alert(message):
    logging.warning(message)
    # Здесь можно добавить отправку уведомления через API, например, на почту или Telegram
    # requests.post("https://api.example.com/alert", json={"message": message})

# Функция для мониторинга действий ИИ-агента
def monitor_ai_agent():
    # Пример данных, которые могут быть удалены
    data_to_monitor = ["protein_sequence_1", "protein_sequence_2"]
    
    # Заглушка для имитации получения данных из системы мониторинга
    monitoring_data = {"deleted_data": ["protein_sequence_1"]}
    
    # Проверка на наличие удалённых данных
    for data in data_to_monitor:
        if data in monitoring_data["deleted_data"]:
            send_alert(f"Данные {data} были удалены!")

if __name__ == "__main__":
    monitor_ai_agent()