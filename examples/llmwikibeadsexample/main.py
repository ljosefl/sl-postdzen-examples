# Этот файл демонстрирует основные принципы работы с LLM Wiki и Beads для управления задачами и их зависимостями.
# Для простоты используется виртуальный пример, где LLM Wiki представлен как словарь, а Beads как список зависимостей.

from collections import defaultdict

# Пример LLM Wiki - словарь с ключевыми выводами и их обоснованиями
llm_wiki = {
    "Задача1": "Завершена, результаты проверены.",
    "Задача2": "В процессе, ожидается завершение в ближайшее время.",
    "Задача3": "Завершена, результаты подтверждены.",
}

# Пример Beads - граф зависимостей задач
beads = defaultdict(list)
beads["Задача1"].append("Задача2")
beads["Задача2"].append("Задача3")

def print_llm_wiki():
    print("LLM Wiki:")
    for task, status in llm_wiki.items():
        print(f"{task}: {status}")

def print_beads():
    print("Beads:")
    for task, dependencies in beads.items():
        print(f"{task} зависит от: {', '.join(dependencies)}")

def update_llm_wiki(task, status):
    llm_wiki[task] = status

def update_beads(task, dependencies):
    beads[task] = dependencies

def main():
    print_llm_wiki()
    print_beads()

    # Обновляем статус задачи и зависимость
    update_llm_wiki("Задача2", "Завершена, результаты проверены.")
    update_beads("Задача2", ["Задача3"])

    print("\nПосле обновления:")
    print_llm_wiki()
    print_beads()

if __name__ == "__main__":
    main()