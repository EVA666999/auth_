from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from drf_spectacular.utils import extend_schema
from authentication.permissions import HasModelPermission
from .serializers import UpdateRulesSerializer
from authentication.models import User, Role, Resource, Permission
from authentication.serializers import UserProfileSerializer, ResourceSerializer
from authentication.mixins import UserResponseMixin


class UserAccessViewSet(viewsets.ViewSet, UserResponseMixin):
    """
    ViewSet для управления правами пользователей
    """
    permission_classes = [IsAuthenticated]
    resource_name = 'user_management'

    @extend_schema(
        summary="Мои права",
        description="Возвращает права текущего пользователя",
        responses={
            200: {'description': 'Права получены'},
            401: {'description': 'Требуется аутентификация'}
        },
        tags=["Пользователь"]
    )
    @action(detail=False, methods=['get'])
    def me(self, request):
        """Получение прав текущего пользователя"""
        user = request.user
        return Response({
            'user': {
                'id': user.id,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'is_active': user.is_active,
                'roles': [role.name for role in user.roles.all()]
            }
        })

    @extend_schema(
        summary="Права пользователя",
        description="Возвращает права указанного пользователя (только для администраторов)",
        responses={
            200: {'description': 'Права получены'},
            401: {'description': 'Требуется аутентификация'},
            403: {'description': 'Доступ запрещен - требуется роль администратора'},
            404: {'description': 'Пользователь не найден'}
        },
        tags=["Администрирование"]
    )
    @action(detail=True, methods=['get'], permission_classes=[IsAuthenticated, HasModelPermission])
    def rules(self, request, pk=None):
        """Получение прав указанного пользователя (только для администраторов)"""
        try:
            user = User.objects.get(id=pk, is_active=True)
        except User.DoesNotExist:
            return Response({'error': 'Пользователь не найден'}, status=status.HTTP_404_NOT_FOUND)

        # Получаем все разрешения пользователя по ресурсам
        user_permissions = {}
        for role in user.roles.all():
            for permission in role.permissions.all():
                resource_name = permission.resource.name
                if resource_name not in user_permissions:
                    user_permissions[resource_name] = []
                user_permissions[resource_name].append(permission.action)

        return Response({
            'user': {
                'id': user.id,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'is_active': user.is_active,
                'roles': [role.name for role in user.roles.all()],
                'permissions': user_permissions
            }
        })

    @extend_schema(
        summary="Обновление ролей",
        description="Позволяет администратору изменять роли пользователей",
        request=UpdateRulesSerializer,
        responses={
            200: {'description': 'Роли обновлены'},
            400: {'description': 'Неверные данные'},
            403: {'description': 'Доступ запрещен - требуется роль администратора'}
        },
        tags=["Администрирование"]
    )
    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated, HasModelPermission])
    def update_roles(self, request):
        """Обновление ролей пользователя (только для администраторов)"""
        serializer = UpdateRulesSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        user_id = serializer.validated_data['user_id']
        role_names = serializer.validated_data['role_names']

        try:
            user = User.objects.get(id=user_id, is_active=True)
        except User.DoesNotExist:
            return Response({'error': 'Пользователь не найден'}, status=status.HTTP_404_NOT_FOUND)

        # Очищаем текущие роли
        user.roles.clear()
        
        # Добавляем новые роли
        for role_name in role_names:
            try:
                role = Role.objects.get(name=role_name)
                user.roles.add(role)
            except Role.DoesNotExist:
                return Response({'error': f'Роль {role_name} не найдена'}, status=status.HTTP_400_BAD_REQUEST)

        # Устанавливаем is_staff и is_superuser для админов
        user.is_staff = 'admin' in role_names
        user.is_superuser = user.is_staff
        user.save()

        return Response({
            'message': 'Роли обновлены',
            'user': {
                'id': user.id,
                'email': user.email,
                'roles': [role.name for role in user.roles.all()],
                'is_staff': user.is_staff,
                'is_superuser': user.is_superuser
            }
        })


class ResourceViewSet(viewsets.ModelViewSet):
    """
    ViewSet для работы с ресурсами
    """
    queryset = Resource.objects.all()
    serializer_class = ResourceSerializer
    permission_classes = [IsAuthenticated, HasModelPermission]
    resource_name = 'resource_management'
    
    # Отключаем автоматические методы в OpenAPI
    @extend_schema(exclude=True)
    def list(self, request, *args, **kwargs):
        """Отключен - список ресурсов недоступен"""
        return Response({'error': 'Метод не поддерживается'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
    
    @extend_schema(exclude=True)
    def update(self, request, *args, **kwargs):
        """Отключен - обновление ресурсов недоступно"""
        return Response({'error': 'Метод не поддерживается'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)
    
    @extend_schema(exclude=True)
    def partial_update(self, request, *args, **kwargs):
        """Отключен - частичное обновление ресурсов недоступно"""
        return Response({'error': 'Метод не поддерживается'}, status=status.HTTP_405_METHOD_NOT_ALLOWED)

    @extend_schema(
        summary="Просмотр ресурса",
        description="Возвращает информацию о конкретном ресурсе",
        responses={
            200: ResourceSerializer,
            401: {'description': 'Требуется аутентификация'},
            404: {'description': 'Ресурс не найден'}
        },
        tags=["Ресурсы"]
    )
    def retrieve(self, request, pk=None):
        """Просмотр конкретного ресурса"""
        try:
            resource = Resource.objects.get(id=pk)
            serializer = ResourceSerializer(resource)
            return Response(serializer.data)
        except Resource.DoesNotExist:
            return Response({'error': 'Ресурс не найден'}, status=status.HTTP_404_NOT_FOUND)


    @extend_schema(
        summary="Создание нового ресурса",
        description="Создает новый ресурс в системе",
        request=ResourceSerializer,
        responses={
            201: ResourceSerializer,
            400: {'description': 'Ошибка валидации'},
            401: {'description': 'Требуется аутентификация'}
        },
        tags=["Ресурсы"]
    )
    def create(self, request):
        """Создание нового ресурса"""
        serializer = ResourceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @extend_schema(
        summary="Удаление ресурса",
        description="Удаляет ресурс из системы",
        responses={
            204: {'description': 'Ресурс успешно удален'},
            401: {'description': 'Требуется аутентификация'},
            404: {'description': 'Ресурс не найден'}
        },
        tags=["Ресурсы"]
    )
    def destroy(self, request, pk=None):
        """Удаление ресурса"""
        try:
            resource = Resource.objects.get(id=pk)
            resource.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        except Resource.DoesNotExist:
            return Response({'error': 'Ресурс не найден'}, status=status.HTTP_404_NOT_FOUND)
