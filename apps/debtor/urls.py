from django.urls import path

from .views import DebtorListView, DebtorUpdateView

urlpatterns = [
    path('debtors/', DebtorListView.as_view(), name='debtor_list'),
    path('<int:pk>/update/', DebtorUpdateView.as_view(), name='debtor_detail'),
]
