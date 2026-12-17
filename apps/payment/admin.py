from django.contrib import admin

from .models import Payment


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('debtor__fullname', 'debtor__phone', 'createdAt')
    list_filter = ('debtor', 'createdAt')
    search_fields = ('debtor__fullname', 'debtor__phone', 'amount')
    ordering = ('-createdAt', 'debtor__fullname')