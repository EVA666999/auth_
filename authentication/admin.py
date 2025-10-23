from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Role, Permission, Resource


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('email', 'get_full_name', 'get_roles_display', 'is_active', 'created_at')
    list_filter = ('is_active', 'created_at', 'updated_at', 'roles')
    search_fields = ('email', 'first_name', 'last_name')
    ordering = ('-created_at',)
    filter_horizontal = ('roles',)
    
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Персональная информация', {'fields': ('first_name', 'last_name')}),
        ('Роли и разрешения', {'fields': ('roles', 'is_active', 'is_staff', 'is_superuser')}),
        ('Важные даты', {'fields': ('last_login',), 'classes': ('collapse',)}),
    )
    
    readonly_fields = ('created_at', 'updated_at')
    
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'last_name', 'password1', 'password2'),
        }),
    )
    
    def get_full_name(self, obj):
        """Полное имя пользователя"""
        if obj.first_name or obj.last_name:
            return f"{obj.first_name} {obj.last_name}".strip()
        return "Без имени"
    get_full_name.short_description = 'Имя'
    
    def get_roles_display(self, obj):
        """Отображение ролей пользователя"""
        roles = obj.roles.all()
        if not roles:
            return "Без ролей"
        
        role_names = {
            'admin': '👑 Админ',
            'editor': '✏️ Редактор', 
            'viewer': '👁️ Наблюдатель'
        }
        
        display_roles = []
        for role in roles:
            display_name = role_names.get(role.name, role.name)
            display_roles.append(display_name)
        
        return ", ".join(display_roles)
    get_roles_display.short_description = 'Роли'


@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('get_display_name', 'description', 'get_permissions_count')
    search_fields = ('name', 'description')
    filter_horizontal = ('permissions',)
    readonly_fields = ('get_display_name', 'get_permissions_count')
    
    def get_display_name(self, obj):
        """Человекочитаемое название роли"""
        role_names = {
            'admin': '👑 Администратор',
            'editor': '✏️ Редактор',
            'viewer': '👁️ Наблюдатель'
        }
        return role_names.get(obj.name, obj.name)
    get_display_name.short_description = 'Роль'
    
    def get_permissions_count(self, obj):
        """Количество разрешений у роли"""
        count = obj.permissions.count()
        return f"{count} разрешений"
    get_permissions_count.short_description = 'Разрешения'


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('get_display_name', 'description', 'created_at', 'get_permissions_count')
    search_fields = ('name', 'description')
    list_filter = ('created_at',)
    readonly_fields = ('get_display_name', 'get_permissions_count')
    
    def get_display_name(self, obj):
        """Человекочитаемое название ресурса"""
        resource_names = {
            'protected_resource': '🔒 Защищенные ресурсы',
            'resource_management': '⚙️ Управление ресурсами'
        }
        return resource_names.get(obj.name, obj.name)
    get_display_name.short_description = 'Ресурс'
    
    def get_permissions_count(self, obj):
        """Количество разрешений для ресурса"""
        count = obj.permissions.count()
        return f"{count} разрешений"
    get_permissions_count.short_description = 'Разрешения'


@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):
    list_display = ('get_display_name', 'resource', 'action', 'get_description')
    search_fields = ('resource__name', 'action')
    list_filter = ('resource', 'action')
    readonly_fields = ('get_display_name', 'get_description')
    
    def get_display_name(self, obj):
        """Человекочитаемое название разрешения"""
        action_names = {
            'read': '👁️ Просмотр',
            'write': '✏️ Создание/Изменение', 
            'delete': '🗑️ Удаление'
        }
        resource_names = {
            'protected_resource': '🔒 Защищенные ресурсы',
            'resource_management': '⚙️ Управление ресурсами'
        }
        
        action_display = action_names.get(obj.action, obj.action)
        resource_display = resource_names.get(obj.resource.name, obj.resource.name)
        
        return f"{action_display} {resource_display}"
    get_display_name.short_description = 'Разрешение'
    
    def get_description(self, obj):
        """Описание разрешения"""
        descriptions = {
            'read': 'Позволяет просматривать информацию',
            'write': 'Позволяет создавать и изменять данные',
            'delete': 'Позволяет удалять данные'
        }
        return descriptions.get(obj.action, '')
    get_description.short_description = 'Описание'
