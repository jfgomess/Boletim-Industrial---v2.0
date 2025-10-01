from django.contrib import admin
from .models import Caminhao

@admin.register(Caminhao)
class CaminhaoAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'fornecedor',
        'placa',
        'hora_saida_fornecedor',
        'hora_chegada_empresa',
        'data_relatorio',
        'calcula_horario',  # mostra a diferença de horas
        'created_at',
    )

    readonly_fields = (
        'calcula_horario',  # somente leitura no formulário
        'created_at',
        'updated_at',
    )

    fieldsets = (
        ('Informações do Caminhão', {
            'fields': (
                'fornecedor',
                'placa',
                'hora_saida_fornecedor',
                'hora_chegada_empresa',
                'data_relatorio',
                'calcula_horario',
            )
        }),
        ('Registros', {
            'fields': ('created_at', 'updated_at')
        }),
    )
