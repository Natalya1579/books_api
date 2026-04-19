from app.database import get_db_connection


def get_items(
        page=1,             # Если не указан, ставим 1
        per_page=10,        # Если не указан, ставим 10
        sort_by=None,       # Если не указан, None - нет сортировки
        order="asc",        # По умолчанию по возрастанию
        price_min=None,     # Минимальная цена не указана
        price_max=None      # Максимальная цена не указана
):
    """
    Берет параметры от пользователя:
        страница
        цена
        сортировка
    Строит sql-запрос, выполняет запрос к БД, возвращает результат
    """

    # Базовый запрос
    query = "SELECT * FROM books WHERE 1=1"
    params = []

    # Фильтр по минимальной цене
    if price_min is not None:
        query += " AND price >= ?"
        params.append(price_min)

    # Фильтр по максимальной цене
    if price_max is not None:
        query += " AND price <= ?"
        params.append(price_max)

    # Сортировка
    if sort_by:
        allowed = ['name', 'price', 'discount']
        if sort_by in allowed:
            direction = "ASC" if order == "asc" else "DESC"
            query += f" ORDER BY {sort_by} {direction}"

    # Пагинация
    offset = (page - 1) * per_page
    query += " LIMIT ? OFFSET ?"
    params.extend([per_page, offset])

    # Выполняем запрос
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(query, params)
    rows = cursor.fetchall()

    items = [dict(row) for row in rows]

    # Считаем общее количество
    count_query = "SELECT COUNT(*) FROM books WHERE 1=1"
    count_params = []

    if price_min is not None:
        count_query += " AND price >= ?"
        count_params.append(price_min)

    if price_max is not None:
        count_query += " AND price <= ?"
        count_params.append(price_max)

    cursor.execute(count_query, count_params)
    total = cursor.fetchone()[0]

    conn.close()
    return items, total
