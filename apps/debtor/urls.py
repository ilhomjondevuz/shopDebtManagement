from django.urls import path

from .views import DebtorListView

urlpatterns = [
    path('debtors/', DebtorListView.as_view(), name='debtor_list'),
]
