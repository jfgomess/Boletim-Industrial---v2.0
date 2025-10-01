from django.db import models
from products.models import Product

class Faturamento(models.Model):

    produto = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='faturamentos')

    valor_comercial = models.IntegerField(null=True, blank=True)
    

    data_relatorio = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        ordering = ['-created_at']

    
    def __str__(self):
        return str(self.produto)