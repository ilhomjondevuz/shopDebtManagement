from django.urls import path

from .views import PaymentHomeView

urlpatterns = [
    path('', PaymentHomeView.as_view(), name='payment_home'),
]