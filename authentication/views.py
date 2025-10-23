from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from django.utils import timezone
from drf_spectacular.utils import extend_schema

from .models import User
from .serializers import (
    UserRegistrationSerializer,
    UserLoginSerializer,
    UserProfileSerializer,
    UserUpdateSerializer,
)
from .mixins import UserResponseMixin
from .constants import MESSAGES, TAGS


class UserViewSet(viewsets.ViewSet, UserResponseMixin):
    """
    ViewSet для управления пользователями
    """
    permission_classes = [IsAuthenticated]

    @extend_schema(
        summary="Регистрация пользователя",
        description="Создание нового пользователя в системе",
        request=UserRegistrationSerializer,
        responses={201: {'description': 'Пользователь успешно зарегистрирован'}},
        tags=[TAGS['AUTH']]
    )
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def register(self, request):
        """Регистрация нового пользователя"""
        serializer = UserRegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        
        return Response(
            self.create_user_response(user, MESSAGES['USER_REGISTERED'], include_tokens=True),
            status=status.HTTP_201_CREATED
        )

    @extend_schema(
        summary="Вход в систему",
        description="Аутентификация пользователя по email и паролю",
        request=UserLoginSerializer,
        responses={200: {'description': 'Успешный вход в систему'}},
        tags=[TAGS['AUTH']]
    )
    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def login(self, request):
        """Вход в систему"""
        serializer = UserLoginSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        
        # Обновляем время последнего входа
        user.last_login = timezone.now()
        user.save(update_fields=['last_login'])
        
        return Response(
            self.create_user_response(user, MESSAGES['USER_LOGIN'], include_tokens=True)
        )

    @extend_schema(
        summary="Выход из системы",
        description="Выход пользователя из системы",
        responses={200: {'description': 'Успешный выход из системы'}},
        tags=[TAGS['AUTH']]
    )
    @action(detail=False, methods=['post'])
    def logout(self, request):
        """Выход из системы"""
        return self.success_response(MESSAGES['USER_LOGOUT'])

    @extend_schema(
        summary="Получение профиля",
        description="Возвращает данные профиля текущего пользователя",
        responses={200: UserProfileSerializer},
        tags=[TAGS['USER']]
    )
    @action(detail=False, methods=['get'])
    def profile(self, request):
        """Получение профиля пользователя"""
        return Response(UserProfileSerializer(request.user).data)

    @extend_schema(
        summary="Обновление профиля",
        description="Позволяет пользователю обновить свои данные",
        request=UserUpdateSerializer,
        responses={200: {'description': 'Профиль успешно обновлен'}},
        tags=[TAGS['USER']]
    )
    @action(detail=False, methods=['put'])
    def update_profile(self, request):
        """Обновление профиля пользователя"""
        serializer = UserUpdateSerializer(request.user, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        
        return self.success_response(
            MESSAGES['PROFILE_UPDATED'],
            {'user': UserProfileSerializer(request.user).data}
        )

    @extend_schema(
        summary="Удаление аккаунта",
        description="Мягкое удаление аккаунта пользователя (is_active=False)",
        responses={200: {'description': 'Аккаунт успешно удален'}},
        tags=[TAGS['USER']]
    )
    @action(detail=False, methods=['delete'])
    def delete_account(self, request):
        """Мягкое удаление аккаунта"""
        user = request.user
        user.is_active = False
        user.save()
        
        return self.success_response(MESSAGES['ACCOUNT_DELETED'])
