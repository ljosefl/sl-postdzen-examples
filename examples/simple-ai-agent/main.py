# Этот файл содержит основной код ИИ-агента, который выполняет рутинные задачи.
import random

class SimpleAIAgent:
    def __init__(self, task):
        self.task = task
        self.steps = {
            "send_email": self._send_email,
            "update_database": self._update_database,
            "generate_report": self._generate_report
        }
    
    def execute(self):
        # Выбор шага на основе текущего состояния системы
        steps = ["send_email", "update_database", "generate_report"]
        next_step = random.choice(steps)
        self.steps[next_step]()
    
    def _send_email(self):
        print("Отправляю электронное письмо...")
    
    def _update_database(self):
        print("Обновляю базу данных...")
    
    def _generate_report(self):
        print("Генерирую отчет...")

if __name__ == "__main__":
    agent = SimpleAIAgent("send_email")
    agent.execute()