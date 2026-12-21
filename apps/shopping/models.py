from django.db import models


class ShoppingConfig(models.Model):
    name = models.CharField(max_length=100)
    createdAt = models.DateTimeField(auto_now_add=True)
    updatedAt = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

    class Meta:
        db_table = 'shopping'
        verbose_name = 'Shopping'
        verbose_name_plural = 'Shoppings'
        ordering = ['-createdAt']