from django.contrib import admin

from .models import ShoppingConfig


@admin.register(ShoppingConfig)
class ShoppingConfigAdmin(admin.ModelAdmin):
    list_display = ('name',)
    list_filter = ('name',)
    search_fields = ('name',)
    ordering = ('name',)