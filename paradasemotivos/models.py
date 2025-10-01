from django.db import models
from products.models import Product


class Paradas(models.Model):

    produto = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='paradas', verbose_name='Produto')

    texto = models.TextField(max_length=100, null=True, blank=True)
    data_relatorio = models.DateField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']