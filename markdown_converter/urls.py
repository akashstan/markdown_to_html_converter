"""
Main URL configuration for the project.
Routes to the admin site and to our 'converter' app.
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('converter.urls')),  # All app URLs live in converter/urls.py
]
