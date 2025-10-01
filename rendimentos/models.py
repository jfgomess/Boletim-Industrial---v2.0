from django.db import models
from django.utils.timezone import now, timedelta
import calendar



class Rendimento(models.Model):

    recebimento = models.FloatField(null=True, blank=True)
    despolpamento = models.FloatField(null=True, blank=True)
    envase = models.FloatField(null=True, blank=True)
    expedicao = models.FloatField(null=True, blank=True)

    data_relatorio = models.DateField(null=True, blank=True)
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


    @classmethod
    def calcular_media_semanal_despolpamento(cls):
        hoje = now().date()
        # Encontrar a última terça-feira
        inicio_semana = hoje - timedelta(days=(hoje.weekday() - 1) % 7)  # segunda=0, terça=1...
        
        # Semana começa na terça
        if hoje.weekday() < 1:  
            inicio_semana -= timedelta(days=7)

        # Fim da semana = sábado por padrão
        fim_semana = inicio_semana + timedelta(days=4)

        # Se tiver registros no domingo ou até próxima terça, estender
        ultimo_registro = cls.objects.filter(created_at__date__gte=inicio_semana).order_by('-created_at').first()
        if ultimo_registro:
            data_ultimo = ultimo_registro.created_at.date()
            if data_ultimo > fim_semana:
                fim_semana = data_ultimo

        # Filtrar registros dentro do período
        registros = cls.objects.filter(created_at__date__range=(inicio_semana, fim_semana))

        total = sum(r.despolpamento or 0 for r in registros)
        qtd = registros.count()

        if qtd == 0:
            return 0

        return f"{round(total / qtd, 2)}%"
    
    
    @staticmethod
    def calcular_media_mensal_despolpamento():
        hoje = now().date()

        # Primeiro e último dia do mês
        primeiro_dia = hoje.replace(day=1)
        ultimo_dia = hoje.replace(day=calendar.monthrange(hoje.year, hoje.month)[1])

        # Filtra registros no mês
        registros = Rendimento.objects.filter(created_at__date__range=(primeiro_dia, ultimo_dia))

        total = sum(r.despolpamento or 0 for r in registros)
        qtd = registros.count()

        # Se não houver registros, retorna 0
        return round(total / qtd, 2) if qtd else 0
    

    class Meta:
        ordering = ['-created_at']