# Файл main.py: Пример программы для проведения контрольных замеров производительности проекта с использованием ИИ-агентов.

import time
from ai_agent import AIAgent  # Предполагаемый импорт ИИ-агента

class ProjectPerformance:
    def __init__(self, task_duration_before_ai, task_duration_with_ai):
        self.task_duration_before_ai = task_duration_before_ai
        self.task_duration_with_ai = task_duration_with_ai

    def measure_performance(self):
        # Инициализация ИИ-агента
        ai_agent = AIAgent()
        
        # Замер времени выполнения задачи до использования ИИ
        start_time = time.time()
        self.task_before_ai()
        end_time = time.time()
        self.task_duration_before_ai = end_time - start_time

        # Замер времени выполнения задачи с использованием ИИ
        start_time = time.time()
        self.task_with_ai(ai_agent)
        end_time = time.time()
        self.task_duration_with_ai = end_time - start_time

        # Вывод результатов
        print(f"Время выполнения задачи до использования ИИ: {self.task_duration_before_ai:.2f} секунд")
        print(f"Время выполнения задачи с использованием ИИ: {self.task_duration_with_ai:.2f} секунд")

    def task_before_ai(self):
        # Пример задачи без ИИ
        time.sleep(2)  # Имитация работы над задачей в течение 2 секунд

    def task_with_ai(self, ai_agent):
        # Пример задачи с ИИ
        time.sleep(0.5)  # Имитация работы над задачей с ИИ в течение 0.5 секунд
        ai_agent.improve_performance()  # Имитация улучшения производительности ИИ

if __name__ == "__main__":
    project_performance = ProjectPerformance(0, 0)
    project_performance.measure_performance()