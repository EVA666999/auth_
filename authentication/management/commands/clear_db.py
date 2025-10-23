from django.core.management.base import BaseCommand
from django.db import connection

class Command(BaseCommand):
    help = 'Clear all data from database'

    def handle(self, *args, **options):
        with connection.cursor() as cursor:
            # Отключаем проверку внешних ключей
            cursor.execute("SET session_replication_role = replica;")
            
            # Очищаем таблицы в правильном порядке
            cursor.execute("DELETE FROM users_roles;")
            cursor.execute("DELETE FROM authentication_role_permissions;")
            cursor.execute("DELETE FROM users;")
            cursor.execute("DELETE FROM permissions;")
            cursor.execute("DELETE FROM authentication_role;")
            cursor.execute("DELETE FROM resources;")
            
            # Включаем проверку внешних ключей обратно
            cursor.execute("SET session_replication_role = DEFAULT;")
            
        self.stdout.write(
            self.style.SUCCESS('Database cleared successfully!')
        )
