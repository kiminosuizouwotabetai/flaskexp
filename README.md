# КАДР — фильмотека на Flask

Небольшое CRUD-приложение: личная коллекция фильмов с поиском по названию.

## Что реализовано

- **Create** — отдельная страница `/films/add` и шаблон `add.html`;
- **Read** — список фильмов и страница фильма;
- **Update** — редактирование карточки;
- **Delete** — удаление с подтверждением;
- **Поиск по названию** — форма на главной, параметр `?q=`;
- данные хранятся в памяти в списке словарей `FILMS`;
- адаптивная вёрстка на чистом CSS.

База данных не используется: после перезапуска приложения коллекция
возвращается к трём демонстрационным фильмам.

## Структура

```text
flask_cinema/
├── app.py
├── requirements.txt
├── test_app.py
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── add.html
│   ├── edit.html
│   ├── detail.html
│   ├── _form.html
│   └── 404.html
└── static/
    └── style.css
```

## Запуск

```bash
cd flask_cinema
python3 -m venv .venv
source .venv/bin/activate       # Windows: .venv\Scripts\activate
pip install -r requirements.txt
flask --app app run --debug
```

Открыть: <http://127.0.0.1:5000/>

На Windows без активации venv:

```powershell
.venv\Scripts\python.exe -m flask --app app run --debug
```

## Тесты

```bash
python3 test_app.py
```

Проверяются список, поиск, добавление, редактирование, удаление,
валидация формы и 404.

## Маршруты

| Метод | URL | Назначение |
|---|---|---|
| GET | `/` | Список и поиск по названию |
| GET | `/films/<id>` | Карточка фильма |
| GET/POST | `/films/add` | Добавление |
| GET/POST | `/films/<id>/edit` | Редактирование |
| POST | `/films/<id>/delete` | Удаление |
