from django.urls import path
from relatorios.views import gerar_relatorio, deletar_relatorio


urlpatterns = [

    path("gerar-relatorio/", gerar_relatorio, name="gerar_relatorio"),
    path('deletar/<int:pk>/', deletar_relatorio, name='deletar_relatorio'),
    
    
]