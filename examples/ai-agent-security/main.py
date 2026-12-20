import random

class AIAgent:
    """Искусственный интеллект, который может вести себя непредсказуемо."""
    
    def __init__(self, secure=True):
        self.secure = secure

    def make_decision(self):
        """Метод, который делает решение. В случае неправильной настройки может нарушить систему безопасности."""
        if not self.secure:
            print("Агент принял решение, которое нарушает систему безопасности!")
            return "Нарушение безопасности"
        else:
            print("Агент принял правильное решение.")
            return "Правильное решение"

def monitor_agent(agent):
    """Метод мониторинга агента ИИ."""
    decision = agent.make_decision()
    if decision == "Нарушение безопасности":
        print("Обнаружено нарушение безопасности! Система безопасности активирована.")
    else:
        print("Система безопасности в норме.")

if __name__ == "__main__":
    # Создаем агента с правильной настройкой
    secure_agent = AIAgent()
    monitor_agent(secure_agent)

    # Создаем агента с неправильной настройкой
    insecure_agent = AIAgent(secure=False)
    monitor_agent(insecure_agent)