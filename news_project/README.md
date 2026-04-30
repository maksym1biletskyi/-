# 📰 Система керування новинами

Django-додаток для публікації та управління новинними статтями з підтримкою авторизації, коментарів та тегів.

## Функціонал

- **Реєстрація / Вхід / Вихід** — вбудована система авторизації Django
- **Статті** — CRUD операції, статус "чернетка" або "опублікована"
- **Теги** — фільтрація публічних статей за тегами
- **Коментарі** — додавання та видалення коментарів до статей
- **Панель адміністратора** — повне управління всіма моделями

## Запуск проєкту

### 1. Клонування репозиторію

```bash
git clone <URL_репозиторію>
cd news-project
```

### 2. Встановлення uv (якщо ще не встановлено)

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### 3. Встановлення залежностей

```bash
uv sync
```

### 4. Виконання міграцій

```bash
cd app
uv run python manage.py migrate
```

### 5. Створення адміністратора

```bash
uv run python manage.py createsuperuser
```

### 6. Запуск сервера

```bash
uv run python manage.py runserver
```

Відкрийте браузер: http://127.0.0.1:8000

Адмінка: http://127.0.0.1:8000/admin

## Структура проєкту

```
news-project/
├── app/
│   ├── core/           # Налаштування Django
│   │   ├── settings.py
│   │   └── urls.py
│   ├── news/           # Додаток новин
│   │   ├── models.py   # Article, Comment, Tag
│   │   ├── views.py    # CRUD views
│   │   ├── forms.py    # ArticleForm, CommentForm
│   │   ├── urls.py
│   │   └── admin.py
│   ├── users/          # Аутентифікація
│   │   ├── views.py    # register, login, logout
│   │   ├── forms.py
│   │   └── urls.py
│   ├── templates/      # HTML шаблони
│   │   ├── base.html
│   │   ├── news/
│   │   └── users/
│   └── manage.py
├── pyproject.toml
├── .gitignore
└── README.md
```

## Моделі

| Модель | Поля |
|--------|------|
| **Article** | title, text, author (FK User), image, status, tags (M2M), created_at, updated_at |
| **Comment** | article (FK), author (FK User), text, created_at |
| **Tag** | name, slug |

## URL маршрути

| URL | Опис | Доступ |
|-----|------|--------|
| `/` | Список публічних статей | Усі |
| `/articles/<pk>/` | Деталі статті | Усі |
| `/articles/create/` | Створити статтю | Авторизовані |
| `/articles/<pk>/edit/` | Редагувати статтю | Автор / Адмін |
| `/articles/<pk>/delete/` | Видалити статтю | Автор / Адмін |
| `/my/` | Мої статті (включно з чернетками) | Авторизовані |
| `/user/<username>/` | Статті користувача | Усі |
| `/user/<username>/comments/` | Коментарі користувача | Усі |
| `/users/register/` | Реєстрація | Анонім |
| `/users/login/` | Вхід | Анонім |
| `/users/logout/` | Вихід (POST) | Авторизовані |
| `/admin/` | Панель адміністратора | Адмін |
