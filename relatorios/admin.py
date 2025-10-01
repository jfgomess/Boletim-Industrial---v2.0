from django.contrib import admin
from relatorios.models import RelatorioGerado


@admin.register(RelatorioGerado)
class RelatorioAdmin(admin.ModelAdmin):

    list_display = ['id', 'data_relatorio', 'arquivo', 'criado_em']
    search_fields = ['data_relatorio']
