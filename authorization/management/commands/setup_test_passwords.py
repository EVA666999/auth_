from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model

User = get_user_model()


class Command(BaseCommand):
    help = 'Устанавливает правильные пароли для тестовых пользователей'

    def handle(self, *args, **options):
        self.stdout.write('Setting up test passwords...')

        # Словарь пользователей и их паролей
        test_users = {
            'admin@example.com': 'admin123',
            'editor@example.com': 'editor123',
            'viewer@example.com': 'viewer123',
        }

        for email, password in test_users.items():
            try:
                user = User.objects.get(email=email)
                user.set_password(password)
                user.save()
                self.stdout.write(f'Password set for {email}')
            except User.DoesNotExist:
                self.stdout.write(f'User {email} not found')

        self.stdout.write(
            self.style.SUCCESS('Test passwords set successfully!')
        )
        self.stdout.write('\nTest users:')
        self.stdout.write('- admin@example.com / admin123 (admin)')
        self.stdout.write('- editor@example.com / editor123 (editor)')
        self.stdout.write('- viewer@example.com / viewer123 (viewer)')
