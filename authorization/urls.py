from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

# Создаем router для ViewSets
router = DefaultRouter()
router.register(r'users', views.UserAccessViewSet, basename='users')
router.register(r'resource-management', views.ResourceViewSet, basename='resource-management')

urlpatterns = [
    # ViewSet URLs
    path('', include(router.urls)),
]
