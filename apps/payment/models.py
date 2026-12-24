from django.db import models


class Payment(models.Model):
    debtor = models.ForeignKey('debtor.Debtor', on_delete=models.CASCADE, verbose_name='Qarzdor', related_name='payments')
    amount = models.DecimalField(max_digits=12, decimal_places=2, verbose_name='To\'langan summa')
    description = models.TextField(null=True, blank=True, verbose_name='Izoh')
    createdAt = models.DateTimeField(auto_now_add=True, verbose_name='To\'lov vaqti')
    updatedAt = models.DateTimeField(auto_now=True, verbose_name='Oxirgi o\'zgartirilgan vaqt')

    def __str__(self):
        return f"{self.debtor} - {self.amount}"

    class Meta:
        db_table = 'payments'
        verbose_name = 'To\'lov'
        verbose_name_plural = 'To\'lovlar'
        ordering = ['-createdAt']

    def totalPaymentsAmount(self):
        totalPaymentsAmount = 0
        debtor = self.debtor
        for payment in debtor.payments.all():
            totalPaymentsAmount += payment.amount
        return totalPaymentsAmount