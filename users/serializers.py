from django.contrib.auth import get_user_model
from rest_framework.serializers import ModelSerializer, EmailField, CharField
from django.utils.crypto import get_random_string

User = get_user_model()


class UserSerializer(ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'email', 'username', 'first_name', 'last_name', 'phone', 'role')


class SignUpSerializer(ModelSerializer):
    email = EmailField()
    password = CharField(write_only=True)

    class Meta:
        model = User
        fields = ('email', 'username', 'password', 'role')

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(**validated_data)
        user.is_active = False
        user.activation_code = get_random_string(48)
        user.set_password(password)
        user.save()
        return user