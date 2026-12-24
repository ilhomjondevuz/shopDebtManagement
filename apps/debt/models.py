from django.db import models

from apps.debtor.models import Debtor


class Debt(models.Model):
    debtor = models.ForeignKey('debtor.Debtor', on_delete=models.CASCADE, related_name='debts', verbose_name='Qrazdor')
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='Qarzi')
    description = models.TextField(verbose_name='Izoh', blank=True, null=True)
    createdAt = models.DateTimeField(auto_now_add=True, verbose_name='Qarz yozilgan vaqt')
    updatedAt = models.DateTimeField(auto_now=True, verbose_name='Qarz yozilgan vaqt')
    isActive = models.BooleanField(default=True, verbose_name='Aktivligi')

    def __str__(self):
        return f"{self.debtor.fullname}: {self.amount}"

    class Meta:
        db_table = 'debts'
        ordering = ['-createdAt']
        verbose_name = 'Qarz'
        verbose_name_plural = 'Qarzlar'