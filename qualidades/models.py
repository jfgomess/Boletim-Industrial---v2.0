from django.db import models
from products.models import Product


class Qualidade(models.Model):

    produto = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='qualidades', verbose_name='Produto')

    ecoli = models.CharField(null=True, blank=True)
    bolor_levedura = models.CharField(max_length=100, null=True, blank=True)
    staphy = models.CharField(max_length=100, null=True, blank=True)
    enterobacteria = models.CharField(max_length=100, null=True, blank=True)
    pasteurizado = models.BooleanField(default=False)
    solido = models.FloatField(null=True, blank=True)
    ph = models.FloatField(null=True, blank=True)
    borra = models.FloatField(null=True, blank=True)
    brix = models.FloatField(null=True, blank=True)
    acidez = models.FloatField(null=True, blank=True)

    data_relatorio = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        ordering = ['-created_at']

    
    def __str__(self):
        return str(self.produto)
    