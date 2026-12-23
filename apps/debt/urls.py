from django.urls import path

from .views import DebtDashboardView, DebtListView

urlpatterns = [
    path('', DebtDashboardView.as_view(), name='home'),
    path('debts/', DebtListView.as_view(), name='debts'),
]