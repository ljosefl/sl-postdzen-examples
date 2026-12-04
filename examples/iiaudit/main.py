# Файл main.py: Основная логика системы разграничения доступа (MCP) для контроля доступа к данным.

from access_control import AccessControl

def main():
    # Создание экземпляра системы разграничения доступа
    access_control = AccessControl()
    
    # Примеры пользователей и их уровней доступа
    users = {
        'alice': 'admin',
        'bob': 'user',
        'charlie': 'guest'
    }
    
    # Загрузка прав доступа для пользователей
    for user, role in users.items():
        access_control.add_user(user, role)
    
    # Попытка доступа к данным
    print("Alice can access admin data:", access_control.check_access('alice', 'admin_data'))
    print("Bob can access admin data:", access_control.check_access('bob', 'admin_data'))
    print("Charlie can access admin data:", access_control.check_access('charlie', 'admin_data'))
    
if __name__ == "__main__":
    main()