from django.contrib import admin

from .models import Debt


@admin.register(Debt)
class DebtAdmin(admin.ModelAdmin):
    list_display = ['debtor', 'amount', 'createdAt']
    search_fields = ['debtor__fullname', 'debtor__phone', 'amount']
    list_filter = ['createdAt', 'debtor']