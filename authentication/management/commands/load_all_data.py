from django.core.management.base import BaseCommand
from django.core.management import call_command
from authentication.models import Role, Permission, User, Resource

class Command(BaseCommand):
    help = 'Load fixtures and setup all permissions and roles in one command'

    def handle(self, *args, **options):
        self.stdout.write('Loading roles and permissions...')
        
        # Загружаем ресурсы, роли и разрешения
        call_command('loaddata', 'fixtures/roles_permissions.json')
        self.stdout.write('Resources, roles and permissions loaded!')
        
        # Загружаем пользователей из фикстур
        self.stdout.write('Loading users...')
        call_command('loaddata', 'fixtures/users_with_roles.json')
        self.stdout.write('Users loaded!')
        
        # Устанавливаем пароли и назначаем роли
        self.stdout.write('Setting passwords and assigning roles...')
        
        users_roles = [
            ('admin@example.com', 'admin'),
            ('editor@example.com', 'editor'),
            ('viewer@example.com', 'viewer')
        ]
        
        for email, role_name in users_roles:
            user = User.objects.get(email=email)
            user.set_password('password123')
            user.save()
            
            role = Role.objects.get(name=role_name)
            user.roles.clear()
            user.roles.add(role)
            self.stdout.write(f'Set password and assigned role {role_name} to {user.email}')
        
        # Настраиваем разрешения для ролей
        self.stdout.write('Setting up role permissions...')
        
        # Получаем роли
        admin_role = Role.objects.get(name='admin')
        editor_role = Role.objects.get(name='editor')
        viewer_role = Role.objects.get(name='viewer')
        
        # Получаем ресурс
        protected_resource = Resource.objects.get(name='protected_resource')
        
        # Получаем разрешения
        protected_read = Permission.objects.get(resource=protected_resource, action='read')
        protected_write = Permission.objects.get(resource=protected_resource, action='write')
        protected_delete = Permission.objects.get(resource=protected_resource, action='delete')
        
        # Назначаем разрешения ролям согласно таблице
        
        # ADMIN: read, write, delete
        admin_role.permissions.clear()
        admin_role.permissions.add(protected_read, protected_write, protected_delete)
        self.stdout.write('Admin role: read, write, delete')
        
        # EDITOR: write
        editor_role.permissions.clear()
        editor_role.permissions.add(protected_write)
        self.stdout.write('Editor role: write')
        
        # VIEWER: read
        viewer_role.permissions.clear()
        viewer_role.permissions.add(protected_read)
        self.stdout.write('Viewer role: read')
        
        # Назначаем роли пользователям
        admin_user = User.objects.get(email='admin@example.com')
        editor_user = User.objects.get(email='editor@example.com')
        viewer_user = User.objects.get(email='viewer@example.com')
        
        admin_user.roles.clear()
        admin_user.roles.add(admin_role)
        
        editor_user.roles.clear()
        editor_user.roles.add(editor_role)
        
        viewer_user.roles.clear()
        viewer_user.roles.add(viewer_role)
        
        self.stdout.write('Users assigned to roles')
        
        self.stdout.write(
            self.style.SUCCESS('All data loaded and configured successfully!')
        )
        
        # Показываем итоговую таблицу
        self.stdout.write('\nFinal permissions table:')
        self.stdout.write('| Role   | protected_resource access |')
        self.stdout.write('| ------ | -------------------------- |')
        self.stdout.write('| admin  | read / write / delete      |')
        self.stdout.write('| editor | write                      |')
        self.stdout.write('| viewer | read                       |')
        
        self.stdout.write('\nLogin credentials:')
        self.stdout.write('admin@example.com / password123')
        self.stdout.write('editor@example.com / password123')
        self.stdout.write('viewer@example.com / password123')
