# Фикстуры для тестовых данных

## Загрузка данных

```bash
# Полная настройка
python manage.py load_all_data

# Очистка базы
python manage.py clear_db
```

## Тестовые пользователи

- `admin@example.com` / `password123` - Администратор (все права)
- `editor@example.com` / `password123` - Редактор (read, write)
- `viewer@example.com` / `password123` - Наблюдатель (только read)

## Роли и права

| Роль   | protected_resource | resource_management |
|--------|-------------------|-------------------|
| admin  | read, write, delete | read, write, delete |
| editor | read, write       | read, write       |
| viewer | read              | read              |

## Структура данных

- **3 роли**: admin, editor, viewer
- **2 ресурса**: protected_resource, resource_management  
- **6 разрешений**: read, write, delete (для каждого ресурса)
- **3 пользователя** с назначенными ролями