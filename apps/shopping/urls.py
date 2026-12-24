from django.urls import path

from .views import ReportsView, SettingsView

urlpatterns = [
    path('reports/', ReportsView.as_view(), name='reports'),
    path('settings/', SettingsView.as_view(), name='settings'),
]