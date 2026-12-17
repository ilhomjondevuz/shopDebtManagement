from django.urls import path

from .views import DebtListView

urlpatterns = [
    path('', DebtListView.as_view(), name='home'),
]