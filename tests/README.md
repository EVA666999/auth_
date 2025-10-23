# Тесты системы прав доступа

## Запуск тестов

```bash
# Все тесты
python manage.py test tests --verbosity=2

# Через скрипт
python tests/run_tests.py
```

## Структура тестов

### test_simple.py (19 тестов)
- Базовые тесты системы
- Проверка импортов и модулей

### test_mock_simple.py (27 тестов)  
- Мок тесты без реальных HTTP запросов
- Система прав доступа
- API endpoints
- OpenAPI документация

## Что тестируется

### Система прав доступа
- ✅ Права администратора (все права)
- ✅ Права редактора (read, write)
- ✅ Права наблюдателя (только read)
- ✅ Проверка HasModelPermission

### API Endpoints
- ✅ `GET /api/v1/authorization/users/me/` - Мои права
- ✅ `GET /api/v1/authorization/users/{id}/rules/` - Права пользователя
- ✅ `GET /api/v1/authorization/resource-management/{id}/` - Просмотр ресурса
- ✅ `POST /api/v1/authorization/resource-management/` - Создание ресурса
- ✅ `DELETE /api/v1/authorization/resource-management/{id}/` - Удаление ресурса

### Обработка ошибок
- ✅ 401 - Неавторизованный доступ
- ✅ 403 - Доступ запрещен
- ✅ 405 - Метод не разрешен

## Результаты

**46 тестов проходят успешно** - система прав доступа работает корректно.