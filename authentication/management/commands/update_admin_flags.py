from django.core.management.base import BaseCommand
from authentication.models import User


class Command(BaseCommand):
    help = 'Обновляет флаги is_staff и is_superuser на основе ролей пользователей'

    def handle(self, *args, **options):
        # Обновляем всех пользователей на основе их ролей
        all_users = User.objects.all()
        admin_count = 0
        non_admin_count = 0
        
        for user in all_users:
            if user.role == 'admin':
                user.is_staff = True
                user.is_superuser = True
                admin_count += 1
                self.stdout.write(
                    self.style.SUCCESS(f'Админ: {user.email} (ID: {user.id}) - is_staff=True, is_superuser=True')
                )
            else:
                user.is_staff = False
                user.is_superuser = False
                non_admin_count += 1
                self.stdout.write(
                    self.style.WARNING(f'Не-админ: {user.email} (ID: {user.id}) - role={user.role}, is_staff=False, is_superuser=False')
                )
            
            user.save(update_fields=['is_staff', 'is_superuser'])
        
        self.stdout.write(
            self.style.SUCCESS(f'Обновлено {admin_count} администраторов и {non_admin_count} не-администраторов')
        )
