from django.contrib import admin
from producoes.models import Producoe


@admin.register(Producoe)
class ProducoeAdmin(admin.ModelAdmin):
    list_display = ('id','produto','data_relatorio','producoe11', 'producoe12','producoe13', 'producoe14', 'calcular_soma')
    readonly_fields = ('created_at', 'updated_at', 'calcular_soma')
    search_fields = ('id','produto')