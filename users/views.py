from django.contrib.auth import get_user_model
from django.db import transaction
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from .serializers import SignUpSerializer
from django.utils.crypto import get_random_string

User = get_user_model()


class SignUpView(APIView):
    @transaction.atomic
    def post(self, request):
        serializer = SignUpSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        return Response({'detail': 'Account created. Please activate your account.', 'activation_code': user.activation_code}, status=status.HTTP_201_CREATED)


class ActivateAccountView(APIView):
    def post(self, request, code: str):
        try:
            user = User.objects.get(activation_code=code, is_active=False)
        except User.DoesNotExist:
            return Response({'detail': 'Invalid or already used activation code.'}, status=status.HTTP_400_BAD_REQUEST)
        user.is_active = True
        user.activation_code = ''
        user.save(update_fields=['is_active', 'activation_code'])
        return Response({'detail': 'Account activated.'}, status=status.HTTP_200_OK)
