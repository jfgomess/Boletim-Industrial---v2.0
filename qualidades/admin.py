from django.contrib import admin
from qualidades.models import Qualidade


@admin.register(Qualidade)
class QualidadeAdmin(admin.ModelAdmin):
    list_display = ['id', 'produto', 'data_relatorio', 'ecoli', 'bolor_levedura', 'staphy', 'enterobacteria', 'pasteurizado', 
                    'solido', 'ph','acidez', 'borra', 'brix', 'created_at']
    
    search_fields = ['data_relatorio', 'produto']