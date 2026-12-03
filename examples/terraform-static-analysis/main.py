# Этот скрипт выполняет статический анализ кода Terraform с использованием Pylint.
# Он предназначен для выявления проблем с избыточностью и непоследовательностью стиля в автоматически сгенерированном коде.

import pylint.lint

def analyze_terraform_code(file_path):
    """
    Функция для анализа кода Terraform с использованием Pylint.
    """
    try:
        # Запуск Pylint с указанным файлом Terraform
        pylint.lint.Run([file_path, "--score=n", "--reports=y"])
    except Exception as e:
        print(f"Произошла ошибка при анализе кода: {e}")

if __name__ == "__main__":
    # Путь к файлу Terraform, который будет анализироваться
    terraform_file_path = "example.tf"
    analyze_terraform_code(terraform_file_path)