from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator


class User(AbstractUser):
    class Roles(models.TextChoices):
        CLIENT = 'client', _('Client')
        RESTAURANT = 'restaurant', _('Restaurant')
        DELIVERY = 'delivery', _('Delivery Person')
        ADMIN = 'admin', _('Admin')

    email = models.EmailField(_('email address'), unique=True)
    phone_regex = RegexValidator(r"^\+?[0-9]{7,15}$", _('Enter a valid phone number'))
    phone = models.CharField(max_length=20, validators=[phone_regex], blank=True)
    role = models.CharField(max_length=20, choices=Roles.choices, default=Roles.CLIENT)
    is_active = models.BooleanField(default=False)
    activation_code = models.CharField(max_length=64, blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def __str__(self) -> str:
        return f"{self.email} ({self.role})"


class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class ClientProfile(TimeStampedModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='client_profile')
    default_address = models.CharField(max_length=255, blank=True)

    def __str__(self) -> str:
        return f"ClientProfile<{self.user.email}>"


class RestaurantProfile(TimeStampedModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='restaurant_profile')
    restaurant_name = models.CharField(max_length=255)
    is_open = models.BooleanField(default=False)

    def __str__(self) -> str:
        return f"RestaurantProfile<{self.restaurant_name}>"


class DeliveryPersonProfile(TimeStampedModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='delivery_profile')
    vehicle_type = models.CharField(max_length=50, blank=True)
    license_number = models.CharField(max_length=100, blank=True)

    def __str__(self) -> str:
        return f"DeliveryProfile<{self.user.email}>"


class AdminProfile(TimeStampedModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='admin_profile')
    can_refund = models.BooleanField(default=True)

    def __str__(self) -> str:
        return f"AdminProfile<{self.user.email}>"
