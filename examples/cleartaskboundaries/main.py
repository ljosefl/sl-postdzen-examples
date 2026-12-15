# Этот скрипт демонстрирует настройку четких границ задачи для AI-агента.
# Он создает простой личный кабинет с онлайн-оплатой, используя фиктивные данные.

class TaskManager:
    def __init__(self, task_description):
        self.task_description = task_description
        self.boundaries = []

    def set_task_boundaries(self, boundaries):
        self.boundaries = boundaries

    def execute_task(self):
        print(f"Выполняется задача: {self.task_description}")
        for boundary in self.boundaries:
            print(f"Проверка границы: {boundary}")
        print("Задача выполнена.")

def main():
    # Описание задачи
    task_description = "Создание личного кабинета с онлайн-оплатой"
    
    # Определение границ задачи
    task_boundaries = [
        "Использовать фиктивные данные для тестирования",
        "Подключить платежный сервис для онлайн-оплаты",
        "Настроить тестирование оплат",
        "Обеспечить юридическую корректность"
    ]
    
    # Создание менеджера задач
    task_manager = TaskManager(task_description)
    task_manager.set_task_boundaries(task_boundaries)
    
    # Выполнение задачи
    task_manager.execute_task()

if __name__ == "__main__":
    main()