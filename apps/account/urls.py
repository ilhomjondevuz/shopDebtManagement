from django.urls import path

from .views import loginView, logoutView, RegisterView

urlpatterns = [
    path('login/', loginView, name='login'),
    path('logout/', logoutView, name='logout'),
    path('register/', RegisterView.as_view(), name='register'),
]