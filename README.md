# API для доступа к данным бизнес-книг МИФ

## Описание проекта
API для получения данных о книгах с фильтрацией, сортировкой, пагинацией.
Данные собраны скрапером с сайта МИФ.

## Технологии   
- Python   
- Flask (веб-фреймворк)    
- SQLite (база данных)  

## Установка и запуск

1. **Клонировать репозиторий**  

`git clone git@github.com:Natalya1579/books_api.git`  
   
2. **Перейти в папку проекта**  

`cd books_api`  

3. **Создать виртуальное окружение**    

Linux/macOS:   

`python3 -m venv venv`  
   
Windows:   

`python -m venv venv`   

4. **Активировать вирутальное окружение**   

Linux/macOS  

`source venv/bin/activate`  
   
Windows  

`source venv/scripts/activate`  

5. **Обновить менеджер пакетов pip**  

`python3 -m pip install --upgrade pip`  

6. **Установить библиотеки из списка зависимостей**  

`pip install -r requirements.txt`  

7. Импортировать данные в SQLite  

`python -m scripts.import_csv_to_sqlite`  

8. Запустить сервер  

`python run.py`  

9. Открыть в браузере  

* Докумментация и интерфейс: `http://localhost:5001/`  
* API: `http://localhost:5001/api/items`  

## Использование    

Сервер запустится на `http://localhost:5001`  
Документация: `http://localhost:5001/`  
Примеры запросов:  
- `GET /api/items?per_page=5`  
- `GET /api/items?page=2&per_page=10`  
- `GET /api/items?price_min=500&price_max=1000`  
- `GET /api/items?sort_by=price&order=desc`  
- `GET /api/items?page=1&per_page=5&price_min=300&sort_by=name`
