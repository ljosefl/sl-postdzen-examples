# Пример программы, демонстрирующей проблемы с учетом зависимостей при использовании ИИ для генерации кода.
import requests

def fetch_data_from_service():
    """
    Функция для извлечения данных из внешнего сервиса.
    """
    try:
        response = requests.get("https://api.example.com/data")
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Ошибка при получении данных из сервиса: {e}")
        return None

def main():
    """
    Основная функция программы.
    """
    data = fetch_data_from_service()
    if data:
        print(f"Полученные данные: {data}")
    else:
        print("Не удалось получить данные.")

if __name__ == "__main__":
    main()