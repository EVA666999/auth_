from django.http import JsonResponse
from django.utils.deprecation import MiddlewareMixin
from django.urls import resolve
from rest_framework_simplejwt.authentication import JWTAuthentication
# Убрали импорт check_permission - теперь используем метод has_permission из User


class AuthorizationMiddleware(MiddlewareMixin):
    """
    Упрощенный middleware для проверки прав доступа
    """
    
    # Словарь соответствия URL -> (resource, action)
    URL_PERMISSIONS = {
        'get-profile': ('protected_resource', 'read'),
        'update-profile': ('protected_resource', 'write'),
        'delete-account': ('protected_resource', 'write'),
        'protected-resource': ('protected_resource', 'read'), # Default for GET
    }
    
    def process_view(self, request, view_func, view_args, view_kwargs):
        """
        Проверяет права доступа перед выполнением view
        """
        # Получаем имя URL
        try:
            resolver_match = resolve(request.path_info)
            url_name = resolver_match.url_name
        except:
            return None  # Если не можем определить URL, пропускаем
        
        # Специальная обработка для 'protected-resource' с query_params
        if url_name == 'protected-resource':
            resource_type = request.GET.get('resource', 'protected_resource')
            action_type = 'read' if request.method == 'GET' else 'write'
            required_permission = (resource_type, action_type)
        elif url_name in self.URL_PERMISSIONS:
            required_permission = self.URL_PERMISSIONS[url_name]
        else:
            return None  # Нет ограничений для этого endpoint
        
        resource_name, action_name = required_permission
        
        # Проверяем аутентификацию через JWT
        jwt_auth = JWTAuthentication()
        try:
            auth_result = jwt_auth.authenticate(request)
            if auth_result:
                request.user, request.auth = auth_result
            else:
                return JsonResponse({
                    'error': 'Требуется аутентификация',
                    'detail': 'Необходимо войти в систему'
                }, status=401)
        except Exception:
            return JsonResponse({
                'error': 'Требуется аутентификация',
                'detail': 'Необходимо войти в систему'
            }, status=401)
        
        # Проверяем активность пользователя
        if not request.user.is_active:
            return JsonResponse({
                'error': 'Аккаунт заблокирован',
                'detail': 'Ваш аккаунт неактивен'
            }, status=401)
        
        # Проверяем права доступа через метод has_permission из модели User
        if not request.user.has_permission(resource_name, action_name):
            return JsonResponse({
                'error': 'Доступ запрещен',
                'detail': f'У вас нет прав для выполнения действия "{action_name}" с ресурсом "{resource_name}"'
            }, status=403)
        
        # Если все проверки пройдены, продолжаем выполнение
        return None
