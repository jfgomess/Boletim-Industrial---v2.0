from django.contrib import admin
from estoque.models import Estoque


@admin.register(Estoque)
class EstoqueAdmin(admin.ModelAdmin):
    list_display = ('id','produto','valor_estoque')
    readonly_fields = ('created_at', 'updated_at')
    search_fields = ('id','produto')

