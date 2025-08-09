from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin

from .models import User, ClientProfile, RestaurantProfile, DeliveryPersonProfile, AdminProfile


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    list_display = ('id', 'email', 'username', 'role', 'is_active', 'is_staff')
    search_fields = ('email', 'username')
    ordering = ('-id',)
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('username', 'first_name', 'last_name', 'phone')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Important dates', {'fields': ('last_login', 'date_joined')}),
        ('Role', {'fields': ('role', 'activation_code')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'username', 'password1', 'password2', 'role', 'is_active')
        }),
    )


@admin.register(ClientProfile)
class ClientProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'default_address', 'created_at')


@admin.register(RestaurantProfile)
class RestaurantProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'restaurant_name', 'is_open', 'created_at')


@admin.register(DeliveryPersonProfile)
class DeliveryPersonProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'vehicle_type', 'created_at')


@admin.register(AdminProfile)
class AdminProfileAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'can_refund', 'created_at')
