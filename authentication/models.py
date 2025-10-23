from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone


class Resource(models.Model):
    """Что-то, к чему можно выдать доступ — API, таблица, раздел и т.п."""
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Ресурс'
        verbose_name_plural = 'Ресурсы'
        db_table = 'resources'
    
    def __str__(self):
        return self.name


class Permission(models.Model):
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE, related_name='permissions')
    action = models.CharField(max_length=50)
    
    class Meta:
        unique_together = ['resource', 'action']
        verbose_name = 'Разрешение'
        verbose_name_plural = 'Разрешения'
        db_table = 'permissions'
    
    def __str__(self):
        return f"{self.resource.name} - {self.action}"


class Role(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)
    permissions = models.ManyToManyField(Permission, blank=True, related_name='roles')

    def __str__(self):
        return self.name


class User(AbstractUser):
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=150, verbose_name='Имя')
    last_name = models.CharField(max_length=150, verbose_name='Фамилия')
    roles = models.ManyToManyField(Role, blank=True, related_name='users')
    is_active = models.BooleanField(default=True, verbose_name='Активен')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name']

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
        db_table = 'users'

    def __str__(self):
        return f"{self.first_name} ({self.email})"

    @property
    def full_name(self):
        return f"{self.last_name} {self.first_name}"

    def has_permission(self, resource_name, action):
        """Проверка, есть ли у пользователя нужное разрешение через роли"""
        return self.roles.filter(
            permissions__resource__name=resource_name, 
            permissions__action=action
        ).exists()
    
    def get_resource_permissions(self, resource_name):
        """Получение всех разрешений пользователя для конкретного ресурса"""
        return self.roles.filter(
            permissions__resource__name=resource_name
        ).values_list('permissions__action', flat=True).distinct()
