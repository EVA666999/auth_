#!/usr/bin/env python
"""
Скрипт для запуска всех тестов
"""
import os
import sys
import django
from django.conf import settings
from django.test.utils import get_runner

if __name__ == "__main__":
    # Добавляем текущую директорию в путь
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "auth_system.settings")
    django.setup()
    TestRunner = get_runner(settings)
    test_runner = TestRunner()
    failures = test_runner.run_tests(["tests.test_simple", "tests.test_mock_simple"])
    if failures:
        sys.exit(bool(failures))
