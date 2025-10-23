#!/usr/bin/env python
"""
Скрипт для генерации схемы OpenAPI
"""
import os
import sys
import django

# Добавляем путь к проекту
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Настраиваем Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'auth_system.settings')
django.setup()

from drf_spectacular.management.commands.spectacular import Command as SpectacularCommand

if __name__ == '__main__':
    # Генерируем схему
    command = SpectacularCommand()
    command.handle(
        file='openapi-schema.yml',
        format='yaml',
        urlconf='auth_system.urls'
    )
    print("Схема OpenAPI сгенерирована: openapi-schema.yml")
