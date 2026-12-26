import subprocess
import os

def check_server(repo_url):
    # Скачиваем репозиторий
    repo_name = repo_url.split('/')[-1]
    if os.path.exists(repo_name):
        print(f"Репозиторий {repo_name} уже существует. Удалите его вручную или измените URL.")
        return
    os.system(f"git clone {repo_url}")
    
    # Переходим в директорию репозитория
    os.chdir(repo_name)
    
    # Устанавливаем зависимости
    try:
        subprocess.run(['npm', 'install'], check=True)
    except subprocess.CalledProcessError:
        print(f"Ошибка при установке зависимостей для {repo_url}")
        return
    
    # Проверяем команду из README
    try:
        with open('README.md', 'r') as file:
            lines = file.readlines()
            for line in lines:
                if 'npx' in line:
                    command = line.strip().split(' ')[1:]
                    subprocess.run(command, check=True)
                    print(f"Команда из README для {repo_url} выполнена успешно.")
                    return
    except FileNotFoundError:
        print(f"Файл README.md не найден для {repo_url}")
    
    print(f"Не удалось найти команду npx в README для {repo_url}")

if __name__ == "__main__":
    # Пример URL репозитория
    repo_url = "https://github.com/date-fns/date-fns"
    check_server(repo_url)