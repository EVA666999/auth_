from django.contrib.auth import get_user_model
from django.db import transaction

User = get_user_model()


class UserService:
    """Сервис для работы с пользователями"""
    
    @staticmethod
    def create_user_with_roles(user_data, role_names=None):
        """Создает пользователя с назначенными ролями"""
        with transaction.atomic():
            user = User.objects.create_user(**user_data)
            if role_names:
                UserService.assign_roles_to_user(user, role_names)
            return user
    
    @staticmethod
    def assign_roles_to_user(user, role_names):
        """Назначает роли пользователю"""
        from .models import Role
        
        user.roles.clear()
        for role_name in role_names:
            try:
                role = Role.objects.get(name=role_name)
                user.roles.add(role)
            except Role.DoesNotExist:
                raise ValueError(f'Роль {role_name} не найдена')
        
        # Обновляем is_staff и is_superuser
        user.is_staff = 'admin' in role_names
        user.is_superuser = user.is_staff
        user.save()
    
    @staticmethod
    def get_user_permissions(user):
        """Получает все разрешения пользователя через роли"""
        permissions = set()
        for role in user.roles.all():
            for permission in role.permissions.all():
                permissions.add(f"{permission.resource}:{permission.action}")
        return list(permissions)


class ResponseBuilder:
    """Утилита для создания стандартизированных ответов"""
    
    @staticmethod
    def success(message, data=None, status_code=200):
        """Создает успешный ответ"""
        response_data = {'message': message}
        if data:
            response_data.update(data)
        return response_data, status_code
    
    @staticmethod
    def error(error_message, status_code=400):
        """Создает ответ об ошибке"""
        return {'error': error_message}, status_code
    
    @staticmethod
    def user_response(user, message, include_roles=True):
        """Создает ответ с данными пользователя"""
        data = {
            'id': user.id,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'is_active': user.is_active,
        }
        
        if include_roles:
            data['roles'] = [role.name for role in user.roles.all()]
        
        return {'message': message, 'user': data}
