from rest_framework import serializers


class UpdateRulesSerializer(serializers.Serializer):
    """Сериализатор для обновления правил доступа"""
    user_id = serializers.IntegerField(help_text="ID пользователя")
    role_names = serializers.ListField(
        child=serializers.CharField(),
        help_text="Список названий ролей для назначения (admin, editor, viewer)"
    )