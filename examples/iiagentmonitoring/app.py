# Этот скрипт представляет собой простое веб-приложение на Flask, которое будет мониториться и тестироваться.
# Для запуска примера, выполните команду `python app.py` и запустите тесты из main.py.

from flask import Flask

app = Flask(__name__)

@app.route('/')
def homepage():
    return "Главная страница"

@app.route('/api')
def api():
    return {"message": "API доступен"}

if __name__ == "__main__":
    app.run(port=5000)