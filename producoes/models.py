from django.db import models
from products.models import Product

class Producoe(models.Model):

    produto = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='producoes')

    producoe11 = models.IntegerField(null=True, blank=True)
    producoe12 = models.IntegerField(null=True, blank=True)
    producoe13 = models.IntegerField(null=True, blank=True)
    producoe14 = models.IntegerField(null=True, blank=True)

    data_relatorio = models.DateField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    @property
    def calcular_soma(self):
        return sum([self.producoe11 or 0, self.producoe12 or 0, self.producoe13 or 0, self.producoe14 or 0])
    
    class Meta:
        ordering = ['-created_at']

    
    def __str__(self):
        return str(self.produto)