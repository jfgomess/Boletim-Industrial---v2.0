from django.contrib import admin
from .models import Faturamento


@admin.register(Faturamento)
class FaturamentoAdmin(admin.ModelAdmin):
    list_display = ('id','produto','valor_comercial','data_relatorio')
    readonly_fields = ('created_at', 'updated_at')
    search_fields = ('id','produto')