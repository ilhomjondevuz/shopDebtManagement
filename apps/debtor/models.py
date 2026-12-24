from decimal import Decimal

from django.db import models


class Debtor(models.Model):
    fullname = models.CharField(
        max_length=150,
        verbose_name="F.I.SH",
        unique=True,
    )
    phone = models.CharField(
        max_length=20,
        null=True,
        blank=True,
        verbose_name="Telefon raqami"
    )
    address = models.TextField(
        null=True,
        blank=True,
        verbose_name="Manzili"
    )
    information = models.TextField(
        null=True,
        blank=True,
        verbose_name="Ma'lumot"
    )
    photo = models.ImageField(
        null=True,
        blank=True,
        upload_to='debtor/',
    )
    createdAt = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Ro'yxatga olingan vaqt"
    )
    updatedAt = models.DateTimeField(
        auto_now=True,
        verbose_name="Oxirgi o'zgarish vaqti"
    )
    isDebtor = models.BooleanField(default=True)

    def __str__(self):
        return self.fullname

    def totalPaymentsAmount(self):
        total = Decimal('0')

        for payment in self.payments.all():
            total += payment.amount

        return total

    def totalDebtAmount(self):
        total = Decimal('0')

        for debt in self.debts.all():
            total += debt.amount

        total -= self.totalPaymentsAmount()

        return total

    class Meta:
        db_table = 'debtors'
        ordering = ['-createdAt']
        verbose_name = "Qarzdor"
        verbose_name_plural = "Qarzdorlar"