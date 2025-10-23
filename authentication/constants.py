# API Messages
MESSAGES = {
    'USER_REGISTERED': 'Пользователь успешно зарегистрирован',
    'USER_LOGIN': 'Успешный вход в систему',
    'USER_LOGOUT': 'Успешный выход из системы',
    'PROFILE_UPDATED': 'Данные пользователя успешно обновлены',
    'ACCOUNT_DELETED': 'Аккаунт успешно удален. Вы больше не можете войти в систему.',
    'ACCESS_DENIED': 'Доступ запрещен',
    'ROLES_UPDATED': 'Роли обновлены',
    'PERMISSION_GRANTED': 'Доступ разрешен',
}

# API Tags
TAGS = {
    'AUTH': 'Аутентификация',
    'USER': 'Пользователь',
    'RESOURCES': 'Защищенные ресурсы',
    'REPORTS': 'Отчеты',
    'ADMIN': 'Администрирование',
}

# Resource Types
RESOURCE_TYPES = {
    'PROTECTED_RESOURCE': 'protected_resource',
    'REPORT': 'report',
}

# Action Types
ACTION_TYPES = {
    'READ': 'read',
    'WRITE': 'write',
    'READONLY': 'readonly',
    'READ_AND_WRITE': 'read_and_write',
}

# Role Names
ROLES = {
    'ADMIN': 'admin',
    'EDITOR': 'editor',
    'VIEWER': 'viewer',
}
