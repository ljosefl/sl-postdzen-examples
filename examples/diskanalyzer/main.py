# Точка входа в приложение, инициализирует WebView2 и загружает Svelte-приложение
from webview import create_window

def main():
    create_window('Disk Analyzer', 'http://localhost:5000', width=800, height=600)

if __name__ == "__main__":
    main()