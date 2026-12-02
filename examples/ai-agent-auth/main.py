# Пример аутентификации ИИ-агента с использованием OAuth2 и OpenID Connect
import requests

# Функция для получения токена доступа
def get_access_token(client_id, client_secret, token_url):
    # Подготовка данных для запроса
    data = {
        'grant_type': 'client_credentials',
        'client_id': client_id,
        'client_secret': client_secret
    }
    # Выполнение запроса к OAuth2 серверу
    response = requests.post(token_url, data=data)
    # Проверка успешности запроса
    if response.status_code == 200:
        return response.json().get('access_token')
    else:
        raise Exception(f"Failed to get access token: {response.text}")

# Функция для выполнения запроса к защищенному API
def protected_api_call(api_url, access_token):
    # Подготовка заголовков для запроса
    headers = {
        'Authorization': f'Bearer {access_token}'
    }
    # Выполнение запроса
    response = requests.get(api_url, headers=headers)
    # Проверка успешности запроса
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Failed to call API: {response.text}")

# Конфигурация
client_id = 'your_client_id'
client_secret = 'your_client_secret'
token_url = 'https://auth.example.com/oauth/token'
api_url = 'https://api.example.com/protected'

# Получение токена доступа
access_token = get_access_token(client_id, client_secret, token_url)

# Выполнение запроса к защищенному API
response = protected_api_call(api_url, access_token)
print(response)