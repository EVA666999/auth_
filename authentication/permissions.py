from rest_framework.permissions import BasePermission


class HasModelPermission(BasePermission):
    """
    Универсальная проверка разрешений через таблицу Permission и Role
    """

    def has_permission(self, request, view):
        """
        Проверяет разрешение пользователя на выполнение действия с ресурсом
        
        Args:
            request: HTTP запрос
            view: ViewSet или View
            
        Returns:
            bool: True если есть разрешение, False иначе
        """
        user = request.user
        if not (user and user.is_authenticated and user.is_active):
            return False

        # Получаем название ресурса из view
        resource_name = getattr(view, 'resource_name', None)
        
        if not resource_name:
            return False  # Без понятия, к чему применить проверку

        # Маппинг HTTP методов на действия
        action_map = {
            'GET': 'read',
            'POST': 'write',
            'PUT': 'write',
            'PATCH': 'write',
            'DELETE': 'delete',
        }
        action = action_map.get(request.method)

        if not action:
            return False

        # Проверка через модель Permission и Role
        return user.has_permission(resource_name=resource_name, action=action)
