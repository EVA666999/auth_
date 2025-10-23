from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import authenticate
from .models import User, Resource, Permission, Role


class BaseUserSerializer(serializers.ModelSerializer):
    """Базовый сериализатор для пользователей"""
    
    class Meta:
        model = User
        fields = ['id', 'email', 'first_name', 'last_name', 'is_active', 'created_at']


class UserRegistrationSerializer(BaseUserSerializer):
    """Сериализатор для регистрации пользователя"""
    password = serializers.CharField(write_only=True, validators=[validate_password])
    password_confirm = serializers.CharField(write_only=True)

    class Meta(BaseUserSerializer.Meta):
        fields = BaseUserSerializer.Meta.fields + ['username', 'password', 'password_confirm']

    def validate(self, attrs):
        if attrs['password'] != attrs['password_confirm']:
            raise serializers.ValidationError("Пароли не совпадают")
        return attrs

    def create(self, validated_data):
        validated_data.pop('password_confirm')
        user = User.objects.create_user(**validated_data)
        return user


class UserLoginSerializer(serializers.Serializer):
    """Сериализатор для входа в систему"""
    email = serializers.EmailField()
    password = serializers.CharField()

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')

        if email and password:
            user = authenticate(username=email, password=password)
            if not user:
                raise serializers.ValidationError('Неверные учетные данные')
            if not user.is_active:
                raise serializers.ValidationError('Аккаунт деактивирован')
            attrs['user'] = user
        return attrs


class UserProfileSerializer(BaseUserSerializer):
    """Сериализатор для профиля пользователя"""
    roles = serializers.SerializerMethodField()
    full_name = serializers.ReadOnlyField()

    class Meta(BaseUserSerializer.Meta):
        fields = BaseUserSerializer.Meta.fields + ['roles', 'full_name']

    def get_roles(self, obj):
        return [role.name for role in obj.roles.all()]


class UserUpdateSerializer(BaseUserSerializer):
    """Сериализатор для обновления пользователя"""
    
    class Meta(BaseUserSerializer.Meta):
        fields = ['first_name', 'last_name', 'email']
        extra_kwargs = {'email': {'required': False}}

    def validate_email(self, value):
        if User.objects.filter(email=value).exclude(id=self.instance.id).exists():
            raise serializers.ValidationError("Пользователь с таким email уже существует")
        return value


class PermissionSerializer(serializers.ModelSerializer):
    """Сериализатор для разрешений"""
    
    class Meta:
        model = Permission
        fields = ['id', 'action']


class ResourceSerializer(serializers.ModelSerializer):
    """Сериализатор для ресурсов"""
    permissions = PermissionSerializer(many=True, read_only=True)
    
    class Meta:
        model = Resource
        fields = ['id', 'name', 'description', 'created_at', 'permissions']


class RoleSerializer(serializers.ModelSerializer):
    """Сериализатор для ролей"""
    
    class Meta:
        model = Role
        fields = ['id', 'name', 'description']
