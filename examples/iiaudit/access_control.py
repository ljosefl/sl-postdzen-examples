# Файл access_control.py: Реализация системы разграничения доступа (MCP).

class AccessControl:
    def __init__(self):
        # Инициализация словаря для хранения прав доступа
        self.access_rights = {}
    
    def add_user(self, user, role):
        # Добавление пользователя с определённым уровнем доступа
        self.access_rights[user] = role
    
    def check_access(self, user, resource):
        # Проверка доступа пользователя к ресурсу
        if user in self.access_rights:
            if self.access_rights[user] == 'admin':
                return True
            elif self.access_rights[user] == 'user':
                if resource != 'admin_data':
                    return True
        return False