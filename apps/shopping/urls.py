from django.urls import path

from .views import ReportsView, settings_view

urlpatterns = [
    path('reports/', ReportsView.as_view(), name='reports'),
    path('settings/', settings_view, name='settings'),
]