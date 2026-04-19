import csv
import os

from app.database import get_db_connection, init_db


def import_csv_to_sqlite(csv_path):
    """Читает csv и загружает данные в таблицу books"""

    # 1. Подготоавливаем БД
    init_db()

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM books")

    # 3. Загружаем данные
    with open(csv_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        count = 0           # счетчик обработки импортируемых книг

        for row in reader:
            # Обрабатываем цену (если пусто -> 0)
            price_str = row.get('price', '')
            if price_str == '':
                price = 0.0
            else:
                price = float(price_str)

            # Обрабатываем скидку (если пусто -> 0)
            discount_str = row.get('discount', '')
            if discount_str == '':
                discount = 0.0
            else:
                discount = float(discount_str)

            # Обрабатываем наличие (True/False)
            in_stock_str = row.get('in_stock', 'False')
            if in_stock_str == 'True' or in_stock_str == 'TRUE':
                in_stock = 1
            else:
                in_stock = 0

            # Обработка названия (если пусто -> "Без названия")
            name = row.get('name', '')
            if name == '':
                name = 'Без названия'

            url = row.get('url', '')

            cursor.execute('''
                INSERT INTO books (name, url, price, in_stock, discount)
                VALUES (?, ?, ?, ?, ?)
            ''', (name, url, price, in_stock, discount))
            count += 1

    conn.commit()

    # Проверяем результат
    count = cursor.execute("SELECT COUNT(*) FROM books").fetchone()[0]
    conn.close()
    print(f"Импортировано {count} книг")


if __name__ == "__main__":
    script_dir = os.path.dirname(
        os.path.abspath(__file__)
    )                                            # получить папку scripts
    project_root = os.path.dirname(script_dir)   # корень проекта
    csv_file = os.path.join(project_root, "data", "books.csv")

    if os.path.exists(csv_file):
        import_csv_to_sqlite(csv_file)
    else:
        print(f"Файл не найден: {csv_file}")
