# Этот скрипт демонстрирует использование ИИ-агентов для автоматического мониторинга и тестирования веб-приложения.
# В данном примере мы используем библиотеку pytest для автоматизации тестирования и мониторинга.

import pytest
import requests

def test_homepage():
    # Проверка доступности главной страницы
    response = requests.get('http://localhost:5000/')
    assert response.status_code == 200

def test_api():
    # Проверка доступности API
    response = requests.get('http://localhost:5000/api')
    assert response.status_code == 200

if __name__ == "__main__":
    pytest.main(['-v'])