# Файл main.py: основной файл для запуска пилота ИИ-агента

import logging
from data_preparation import prepare_data
from integration import integrate_agent
from monitoring import setup_monitoring

logging.basicConfig(level=logging.INFO)

def launch_ai_pilot():
    logging.info("Начинаем подготовку данных...")
    data = prepare_data()
    logging.info("Подготовка данных завершена.")
    
    logging.info("Начинаем интеграцию ИИ-агента...")
    integrated_agent = integrate_agent(data)
    logging.info("Интеграция ИИ-агента завершена.")
    
    logging.info("Начинаем настройку мониторинга...")
    monitoring_setup = setup_monitoring(integrated_agent)
    logging.info("Настройка мониторинга завершена.")
    
    logging.info("Пилот ИИ-агента успешно запущен.")

if __name__ == "__main__":
    launch_ai_pilot()