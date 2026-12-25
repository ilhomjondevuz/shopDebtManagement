from django.db import models


class ShoppingConfig(models.Model):
    name = models.CharField(max_length=100, default="Mening do'konim", verbose_name="Do'kon nomi")
    owner_name = models.CharField(max_length=150, null=True, blank=True, verbose_name="Mas'ul shaxs")
    phone = models.CharField(max_length=20, null=True, blank=True, verbose_name="Telefon raqami")
    address = models.TextField(null=True, blank=True, verbose_name="Manzil")
    footer_note = models.CharField(max_length=255,null=True,  blank=True, verbose_name="Qo'shimcha izoh")
    show_decimal = models.BooleanField(default=True, verbose_name="Summalarda tiyinlarni ko'rsatish")
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    @classmethod
    def load(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'shopping'
        verbose_name = 'Shopping'
        verbose_name_plural = 'Shoppings'
        ordering = ['-createdAt']