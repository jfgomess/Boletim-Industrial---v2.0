from django.db import models


class Product(models.Model):

    produto = models.CharField(max_length=100, null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    class Meta:
        ordering = ['produto']


    def __str__(self):
        return str(self.produto)