from flask import Flask, jsonify, render_template, request

from app.models import get_items

app = Flask(__name__)


def get_params_from_request():
    """
    Разбирает параметры из URL, приводит их к нужному виду.
    Возвращает словарь с параметрами.
    """
    # Пагинация
    try:
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 10))
    except ValueError:
        page = 1
        per_page = 10

    # Сортировка
    sort_by = request.args.get('sort_by')
    order = request.args.get('order', 'asc')

    # Цена
    price_min = request.args.get('price_min')
    price_max = request.args.get('price_max')

    # Превращаем цену в число, если она есть
    if price_min is not None:
        try:
            price_min = float(price_min)
        except ValueError:
            price_min = None

    if price_max is not None:
        try:
            price_max = float(price_max)
        except ValueError:
            price_max = None

    return {
        'page': page,
        'per_page': per_page,
        'sort_by': sort_by if sort_by else None,
        'order': order,
        'price_min': price_min,
        'price_max': price_max
    }


@app.route('/api/items', methods=['GET'])
def get_books():
    """API эндпоинт - возвращает JSON"""

    # 1. Получаем параметры
    params = get_params_from_request()

    # 2. Проверки для API
    if params['page'] < 1:
        return jsonify({'error': 'page должен быть >= 1'}), 400

    if params['per_page'] < 1 or params['per_page'] > 10:
        return jsonify({'error': 'per_page должен быть от 1 до 10'}), 400

    if params['order'] not in ['asc', 'desc']:
        return jsonify({'error': 'order должен быть asc или desc'}), 400

    # 3. Получаем данные из базы
    items, total = get_items(**params)

    # 4. Считаем количество страниц
    if total > 0:
        total_pages = (total + params['per_page'] - 1) // params['per_page']
    else:
        total_pages = 0

    # 5. Возвращаем JSON
    return jsonify({
        'success': True,
        'page': params['page'],
        'per_page': params['per_page'],
        'total': total,
        'total_pages': total_pages,
        'data': items
    })


@app.route('/')
def home():
    """Главная страница - документация API и интерфейс"""
    # 1. Получаем параметры
    params = get_params_from_request()

    # 2. Получаем данные из базы
    items, total = get_items(**params)

    # 3. Считаем количество страниц
    if total > 0:
        total_pages = (total + params['per_page'] - 1) // params['per_page']
    else:
        total_pages = 0

    # 4. Формируем параметры для ссылок пагинации
    current_params = ""
    if params['sort_by']:
        current_params += f"&sort_by={params['sort_by']}"
    if params['order']:
        current_params += f"&order={params['order']}"
    if params['price_min']:
        current_params += f"&price_min={params['price_min']}"
    if params['price_max']:
        current_params += f"&price_max={params['price_max']}"
    if params['per_page']:
        current_params += f"&per_page={params['per_page']}"

    # 5. Возвращаем HTML
    return render_template('docs.html',
                           books=items,
                           total=total,
                           page=params['page'],
                           total_pages=total_pages,
                           current_params=current_params)
