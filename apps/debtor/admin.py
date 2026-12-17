from django.contrib import admin

from .models import Debtor

@admin.register(Debtor)
class DebtorAdmin(admin.ModelAdmin):
    list_display = ('fullname','phone', 'createdAt')
    search_fields = ('fullname','phone', 'address')
    list_filter = ('phone', 'createdAt', 'address')