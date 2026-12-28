# Этот скрипт имитирует систему мониторинга для ИИ-агентов, используя регулярные встречи для оценки состояния работы.
import datetime

class AgentMonitoringSystem:
    def __init__(self, leader_expression):
        self.leader_expression = leader_expression
        self.agents = []

    def add_agent(self, agent):
        self.agents.append(agent)

    def weekly_meeting(self):
        current_time = datetime.datetime.now()
        if current_time.weekday() == 4:  # пятница
            print(f"Регулярная встреча на {current_time}. Оцениваем работу агентов.")
            if self.leader_expression == "спокойный":
                print("Лидер выглядит спокойным и уверенным. Работа проходит успешно.")
            elif self.leader_expression == "тревожный":
                print("Лидер выглядит тревожным. Нужно изучить ситуацию и устранить возможные проблемы.")
            else:
                print("Неизвестное выражение лидера. Необходимо уточнить состояние команды.")

class Agent:
    def __init__(self, name):
        self.name = name

if __name__ == "__main__":
    monitoring_system = AgentMonitoringSystem("спокойный")
    monitoring_system.add_agent(Agent("Agent1"))
    monitoring_system.add_agent(Agent("Agent2"))
    monitoring_system.weekly_meeting()