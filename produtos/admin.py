from django.contrib import admin
from .models import Produto

@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    # Mostrar propriedades e campos importantes na lista do admin
    list_display = (
        'id',
        'data_relatorio',
        'preco_medio',
        'ggf',
        'fruto_lzeppone',
        'fruto_belofruto',
        'fruto_amapa',
        'fruto_tapajos',
        'fruto_organico',
        'fruto_convencional',
        'total_fruto',
        'porcentagem_fruto_organico',
        'porcentagem_fruto_convencional',
        'total_frutoprocessado',
        'total_frutopolpa',
        'total_frutomix',
        'efetiva_processamento',
        'total_frutopolpa',
        'total_frutomix',
        'efetiva_processamento', 
        'perdidas_processamento',
        'aprov_tempo_industrial',
        'aprov_tempo_geral',
        'falta_fruto',
        'falta_fruto_recebimento',
        'falta_fruto_envase',
        'falta_fruto_expedicao',
        'caroco_molhado',
        'caroco_seco',
        'hora_saida', 
        'hora_chegada', 
        'hora_inicio_producao',
        'perda_recebimento', 
        'perda_despolpamento', 
        'perda_ensave', 
        'perda_expedicao',
        'created_at',
    )

    # Campos somente leitura (as propriedades e timestamps)
    readonly_fields = (
        'total_fruto',
        'porcentagem_fruto_organico',
        'porcentagem_fruto_convencional',
        'created_at',
        'updated_at',
    )

    fieldsets = (
        ('Produção', {
            'fields' : (
                'data_relatorio',
            )
        }),
        ('Entrada de Fruto', {
            'fields': (
                'preco_medio','ggf','fruto_lzeppone', 'fruto_belofruto', 'fruto_amapa', 'fruto_tapajos',
                'fruto_organico', 'fruto_convencional',
                'total_fruto', 'porcentagem_fruto_organico', 'porcentagem_fruto_convencional',
            )
        }),
        ('Dados de Processamento', {
            'fields': (
                'total_frutoprocessado', 'total_frutopolpa', 'total_frutomix',
            )
        }),
        ('Aproveitamento do Tempo', {
            'fields' : (
                'efetiva_processamento', 'perdidas_processamento',
                'aprov_tempo_industrial', 'aprov_tempo_geral',
            )
        }),
        ('Tempo Perdido - Setor', {
            'fields': (
                'falta_fruto', 'falta_fruto_recebimento', 'falta_fruto_envase', 'falta_fruto_expedicao',
            )
        }),
        ('Saída do SubProduto', {
            'fields': ('caroco_molhado',)
        }),
        ('Compra do SubProduto', {
            'fields': ('caroco_seco',)
        }),
        ('Dados de Produção', {
            'fields': ('hora_saida', 'hora_chegada', 'hora_inicio_producao')
        }),
        ('Perdas', {
            'fields': ('perda_recebimento', 'perda_despolpamento', 'perda_ensave', 'perda_expedicao')
        }),
        ('Registros', {
            'fields': ('created_at', 'updated_at')
        }),
    )
