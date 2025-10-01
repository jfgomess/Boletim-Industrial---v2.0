from django.db import models
from datetime import datetime, timedelta, date


class Caminhao(models.Model):

    fornecedor = models.CharField(max_length=100, null=True, blank=True)
    placa = models.CharField(max_length=100, null=True, blank=True)
    hora_saida_fornecedor = models.TimeField(null=True, blank=True)
    hora_chegada_empresa = models.TimeField(null=True, blank=True)
    data_relatorio = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def calcula_horario(self):
        if not self.hora_saida_fornecedor or not self.hora_chegada_empresa:
            return None  # ou "N/A"

        dt_saida = datetime.combine(date.today(), self.hora_saida_fornecedor)
        dt_chegada = datetime.combine(date.today(), self.hora_chegada_empresa)

        diferenca = dt_chegada - dt_saida
        if diferenca.total_seconds() < 0:  # caso a chegada seja no dia seguinte
            diferenca += timedelta(days=1)

        horas, resto = divmod(diferenca.total_seconds(), 3600)
        minutos = resto // 60

        return f"{int(horas):02d}:{int(minutos):02d}"
    

    class Meta:
        ordering = ['-created_at']

    
    def __str__(self):
        return str(self.placa)