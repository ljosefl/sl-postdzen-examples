# Этот скрипт демонстрирует, как можно найти и отобразить скрытый блок с классом gl-hidden на странице задачи GitLab.
from bs4 import BeautifulSoup
import requests

# URL страницы задачи GitLab (замените на реальный URL задачи)
url = 'https://gitlab.example.com/example-project/-/issues/1'

# Получаем HTML страницы
response = requests.get(url)
response.raise_for_status()  # Проверяем, что запрос прошел успешно

# Парсим HTML с помощью BeautifulSoup
soup = BeautifulSoup(response.text, 'html.parser')

# Ищем блок с классом gl-hidden
hidden_block = soup.find('div', class_='gl-hidden')

if hidden_block:
    print("Найден скрытый блок:")
    print(hidden_block.prettify())
else:
    print("Скрытый блок не найден.")