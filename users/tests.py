from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from django.contrib.auth import get_user_model


User = get_user_model()


class AuthFlowTests(APITestCase):
    def test_signup_activate_and_token(self):
        # Signup
        url_signup = reverse('signup')
        payload = {
            'email': 'john.doe@example.com',
            'username': 'johndoe',
            'password': 'StrongPassw0rd!',
            'role': 'client',
        }
        res = self.client.post(url_signup, payload, format='json')
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        activation_code = res.data['activation_code']

        # Activation
        url_activate = reverse('activate-account', kwargs={'code': activation_code})
        res2 = self.client.post(url_activate)
        self.assertEqual(res2.status_code, status.HTTP_200_OK)

        # Token obtain
        url_token = reverse('token_obtain_pair')
        res3 = self.client.post(url_token, {'email': payload['email'], 'password': payload['password']}, format='json')
        self.assertEqual(res3.status_code, status.HTTP_200_OK)
        self.assertIn('access', res3.data)
        self.assertIn('refresh', res3.data)
