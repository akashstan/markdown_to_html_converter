"""
URL routes for the converter app.
"""

from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('history/', views.HistoryView.as_view(), name='history'),
    path('history/delete/<int:pk>/', views.delete_conversion, name='delete_conversion'),
    path('history/delete-all/', views.delete_all_conversions, name='delete_all'),
]
