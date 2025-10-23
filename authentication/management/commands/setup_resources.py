from django.core.management.base import BaseCommand
from authentication.models import Resource, Permission, Role


class Command(BaseCommand):
    help = 'Создает базовые ресурсы и разрешения для системы'

    def handle(self, *args, **options):
        self.stdout.write('Создание базовых ресурсов и разрешений...')
        
        # Создаем базовые ресурсы
        resources_data = [
            {
                'name': 'protected_resource',
                'description': 'Защищенные ресурсы для тестирования',
                'actions': ['read', 'write', 'delete']
            }
        ]
        
        created_resources = []
        created_permissions = []
        
        # Создаем ресурсы и разрешения
        for resource_data in resources_data:
            resource, created = Resource.objects.get_or_create(
                name=resource_data['name'],
                defaults={'description': resource_data['description']}
            )
            created_resources.append(resource)
            
            if created:
                self.stdout.write(f'Создан ресурс: {resource.name}')
            
            # Создаем разрешения для ресурса
            for action in resource_data['actions']:
                permission, created = Permission.objects.get_or_create(
                    resource=resource,
                    action=action
                )
                created_permissions.append(permission)
                
                if created:
                    self.stdout.write(f'Создано разрешение: {permission}')
        
        # Создаем базовые роли
        roles_data = [
            {
                'name': 'admin',
                'description': 'Полный доступ ко всем ресурсам',
                'permissions': created_permissions
            },
            {
                'name': 'editor',
                'description': 'Права на запись',
                'permissions': [p for p in created_permissions if p.action == 'write']
            },
            {
                'name': 'viewer',
                'description': 'Права на чтение',
                'permissions': [p for p in created_permissions if p.action == 'read']
            }
        ]
        
        for role_data in roles_data:
            role, created = Role.objects.get_or_create(
                name=role_data['name'],
                defaults={'description': role_data['description']}
            )
            
            if created:
                self.stdout.write(f'Создана роль: {role.name}')
                
                # Назначаем разрешения роли
                role.permissions.set(role_data['permissions'])
                self.stdout.write(f'Назначено {len(role_data["permissions"])} разрешений роли {role.name}')
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Успешно создано:\n'
                f'- {len(created_resources)} ресурс\n'
                f'- {len(created_permissions)} разрешений\n'
                f'- {len(roles_data)} ролей'
            )
        )
