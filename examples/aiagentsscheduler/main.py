# Этот файл является точкой входа для системы, которая распределяет задачи между ИИ-агентами.
# Используется планировщик задач для равномерного распределения нагрузки.

import schedule
import time
from agents import ClaudeCode, Codex, OpenCode

# Инициализация агентов
claude_code = ClaudeCode()
codex = Codex()
opencode = OpenCode()

def schedule_tasks():
    # Распределение задач между агентами
    claude_code.analyze_code()
    codex.generate_text()
    opencode.automatic_process()

# Запланировать задачи на выполнение каждые 5 минут
schedule.every(5).minutes.do(schedule_tasks)

# Бесконечный цикл для выполнения запланированных задач
while True:
    schedule.run_pending()
    time.sleep(1)