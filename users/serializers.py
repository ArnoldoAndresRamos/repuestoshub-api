from rest_framework import serializers
from .models import Usuario, Rol

class RolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rol
        fields = ["id", "nombre", "descripcion"]

class UsuarioSerializer(serializers.ModelSerializer):
    roles = RolSerializer(many=True, read_only=True)
    roles_ids = serializers.PrimaryKeyRelatedField(
        many=True, write_only=True, queryset=Rol.objects.all(), source="roles"
    )

    class Meta:
        model = Usuario
        fields = ["id", "username", "email", "first_name", "last_name",
                  "is_active", "roles", "roles_ids"]
        read_only_fields = ["id", "is_active"]



class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    class Meta:
        model = Usuario
        fields = ["username", "email", "password", "first_name", "last_name"]
    def create(self, validated_data):
        pwd = validated_data.pop("password")
        user = Usuario(**validated_data)
        user.set_password(pwd)
        user.save()
        return user

