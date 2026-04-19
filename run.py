from app.api import app

if __name__ == '__main__':
    print("=" * 50)
    print("Запуск API сервера")
    print("Документация: http://localhost:5001/")
    print("API: http://localhost:5001/api/items")
    print("Для остановки сервера нажмите Ctrl+C")

app.run(debug=True, host='0.0.0.0', port=5001)
