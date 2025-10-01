from django.contrib import admin
from .models import Rendimento


@admin.register(Rendimento)
class RendimentoAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "recebimento",
        "despolpamento",
        "envase",
        "expedicao",
        "data_relatorio",
        "media_semanal_despolpamento",
        "media_mensal_despolpamento",
        "created_at",
        "updated_at",
    )
    list_filter = ("created_at", "updated_at")
    search_fields = ("recebimento", "despolpamento", "envase", "expedicao")

    def media_semanal_despolpamento(self, obj):
        # Chamando o método de classe
        return Rendimento.calcular_media_semanal_despolpamento()
    media_semanal_despolpamento.short_description = "Média Semanal Despolpamento"

    def media_mensal_despolpamento(self, obj):
        # Chamando o método estático
        return Rendimento.calcular_media_mensal_despolpamento()
    media_mensal_despolpamento.short_description = "Média Mensal Despolpamento"
