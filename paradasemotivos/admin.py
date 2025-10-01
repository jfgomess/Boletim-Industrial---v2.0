from django.contrib import admin
from .models import Paradas


@admin.register(Paradas)
class ParadasAdmin(admin.ModelAdmin):
    list_display = ("id","data_relatorio","produto", "texto", "created_at", "updated_at")
    search_fields = ("texto",)
    list_filter = ("created_at", "updated_at")
    readonly_fields = ("created_at", "updated_at")
