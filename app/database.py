import sqlite3
import os


def get_db_connection():
    """Подключается к базе данных"""
    # Создаем папку, если ее нет
    os.makedirs('data', exist_ok=True)

    # Формируем путь к файлу
    db_path = os.path.join('data', 'books.db')
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row

    return conn


def init_db():
    """Создает таблицу для книг"""
    conn = get_db_connection()
    cursor = conn.cursor()

    # Создаем таблицу
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            url TEXT,
            price REAL,
            in_stock INTEGER,
            discount REAL
        )
    ''')
    # Сохраняем таблицу
    conn.commit()
    conn.close()
    print('Table created')
