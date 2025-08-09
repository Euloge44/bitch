"""
ASGI config for core_project project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/asgi/
"""

import os
import django
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from django.core.asgi import get_asgi_application
from django.urls import path

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core_project.settings')

django.setup()

def websocket_application(scope, receive, send):
    # Placeholder websocket app; will be replaced by real routing in Phase 4
    raise NotImplementedError("WebSocket routing not yet configured")

application = ProtocolTypeRouter({
    'http': get_asgi_application(),
    'websocket': AuthMiddlewareStack(
        URLRouter([
            # path('ws/', websocket_application),
        ])
    ),
})
