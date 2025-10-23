from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken


class UserResponseMixin:
    """Миксин для стандартизированных ответов с пользователями"""
    
    def get_user_roles(self, user):
        """Получает роли пользователя"""
        return [role.name for role in user.roles.all()]
    
    def create_user_response(self, user, message, include_tokens=False):
        """Создает стандартизированный ответ с данными пользователя"""
        response_data = {
            'message': message,
            'user': {
                'id': user.id,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'is_active': user.is_active,
                'roles': self.get_user_roles(user)
            }
        }
        
        if include_tokens:
            refresh = RefreshToken.for_user(user)
            response_data['tokens'] = {
                'refresh': str(refresh),
                'access': str(refresh.access_token),
            }
        
        return response_data
    
    def success_response(self, message, data=None, status_code=status.HTTP_200_OK):
        """Создает стандартизированный успешный ответ"""
        response_data = {'message': message}
        if data:
            response_data.update(data)
        return Response(response_data, status=status_code)
    
    def error_response(self, error, status_code=status.HTTP_400_BAD_REQUEST):
        """Создает стандартизированный ответ об ошибке"""
        return Response({'error': error}, status=status_code)


class PermissionMixin:
    """Миксин для работы с разрешениями"""
    
    def get_user_roles(self, user):
        """Получает роли пользователя"""
        return [role.name for role in user.roles.all()]
    
    def create_permission_error_response(self, user, required_permission):
        """Создает стандартизированный ответ об ошибке доступа"""
        return Response({
            'error': 'Доступ запрещен',
            'user_roles': self.get_user_roles(user),
            'required_permission': required_permission
        }, status=status.HTTP_403_FORBIDDEN)
