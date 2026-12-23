from django.urls import path

from .views import DebtDashboardView

urlpatterns = [
    path('', DebtDashboardView.as_view(), name='home'),
]