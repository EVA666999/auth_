# Auth System API

Система аутентификации и авторизации на Django REST Framework с JWT токенами и ролевой моделью доступа.

**Особенности:**
- JWT аутентификация
- Ролевая система доступа (admin/editor/viewer)
- Универсальная проверка прав через HasModelPermission
- Фикстуры для быстрой настройки тестовых данных
- Полное покрытие тестами (46 тестов)

## Быстрый старт

```bash
# 1. Установка
pip install -r requirements.txt

# 2. Настройка БД
# Создайте .env файл:
POSTGRES_USER=postgres
POSTGRES_PASSWORD=Kohkau11999
POSTGRES_DB=auth_db_1
DB_HOST=localhost
DB_PORT=5432

# 3. Запуск
python manage.py migrate
python manage.py load_all_data # для загрузки фикстурут
python manage.py runserver
```

## API

- **Swagger UI**: http://localhost:8000/api/docs/

### Аутентификация
- `POST /api/v1/users/register/` - Регистрация
- `POST /api/v1/users/login/` - Вход
- `GET /api/v1/users/profile/` - Профиль

### Авторизация
- `GET /api/v1/authorization/users/me/` - Мои права
- `GET /api/v1/authorization/users/{id}/rules/` - Права пользователя
- `GET /api/v1/authorization/resource-management/{id}/` - Просмотр ресурса
- `POST /api/v1/authorization/resource-management/` - Создание ресурса
- `DELETE /api/v1/authorization/resource-management/{id}/` - Удаление ресурса

## Тестовые пользователи

- `admin@example.com` / `admin123` - Администратор (все права)
- `editor@example.com` / `editor123` - Редактор (read, write)
- `viewer@example.com` / `viewer123` - Наблюдатель (только read)

## Роли и права

| Роль   | protected_resource | resource_management |
|--------|-------------------|-------------------|
| admin  | read, write, delete | read, write, delete |
| editor | read, write       | read, write       |
| viewer | read              | read              |

## Тесты

```bash
# Запуск всех тестов
python manage.py test tests --verbosity=2
**46 тестов** - проверяют систему прав доступа и все API endpoints.