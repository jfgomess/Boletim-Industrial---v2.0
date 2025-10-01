from django.db import models
from producoes.models import Product


class Produto(models.Model):

    #produto = models.ForeignKey(Product, on_delete=models.PROTECT, related_name='produtos')
    """
    #Sólidos 
    solido11 = models.IntegerField(null=True, blank=True)
    solido12 = models.IntegerField(null=True, blank=True)
    solido13 = models.IntegerField(null=True, blank=True)
    solido14 = models.IntegerField(null=True, blank=True)

    @property
    def calcular_soma(self):
        return sum([self.solido11 or 0, self.solido12 or 0, self.solido13 or 0, self.solido14 or 0])
    
    class Meta:
        ordering = ['-created_at']

    
    def __str__(self):
        return str(self.produto)
    """
    
    #Entrada de Fruto
    fruto_lzeppone = models.IntegerField(null=True, blank=True)
    fruto_belofruto = models.IntegerField(null=True, blank=True)
    fruto_amapa = models.IntegerField(null=True, blank=True)
    fruto_tapajos = models.IntegerField(null=True, blank=True)
    fruto_organico = models.IntegerField(null=True, blank=True)
    fruto_convencional = models.IntegerField(null=True, blank=True)

    @property
    def total_fruto_num(self):

        return sum((self.fruto_lzeppone or 0, 
            self.fruto_belofruto or 0, 
            self.fruto_amapa or 0,
            self.fruto_tapajos or 0, 
            self.fruto_organico or 0, 
            self.fruto_convencional or 0))

    @property
    def total_fruto(self):
        return f"{self.total_fruto_num:,}".replace(",",".")
    
    @property
    def porcentagem_fruto_organico(self):
        total = self.total_fruto_num  # valor numérico
        if total == 0:
            return "0%"
        porc = (self.fruto_organico or 0) / total * 100
        return f"{round(porc, 2)}%"

    @property
    def porcentagem_fruto_convencional(self):
        total = self.total_fruto_num
        if total == 0:
            return "0%"
        porc = (self.fruto_convencional or 0) / total * 100
        return f"{round(porc, 2)}%"

    #Dados de Processamento

    total_frutoprocessado = models.IntegerField(null=True, blank=True)
    total_frutopolpa = models.IntegerField(null=True, blank=True)
    total_frutomix = models.IntegerField(null=True, blank=True)

    #Aproveitamento de Tempo

    efetiva_processamento = models.TimeField(null=True, blank=True)
    perdidas_processamento = models.TimeField(null=True, blank=True)
    aprov_tempo_industrial = models.FloatField(null=True, blank=True)
    aprov_tempo_geral = models.FloatField(null=True, blank=True)

    # Tempo Perdido - Setor

    falta_fruto = models.TimeField(null=True, blank=True)
    falta_fruto_recebimento = models.TimeField(null=True, blank=True)
    falta_fruto_envase = models.TimeField(null=True, blank=True)
    falta_fruto_expedicao = models.TimeField(null=True, blank=True)

    # Saida do SubProduto

    caroco_molhado = models.IntegerField(null=True, blank=True)

    # Compra do SubProduto

    caroco_seco = models.IntegerField(null=True, blank=True)

    # dados de Produção

    hora_saida = models.TimeField(null=True, blank=True)
    hora_chegada = models.TimeField(null=True, blank=True)
    hora_inicio_producao = models.TimeField(null=True, blank=True)

    # Perdas

    perda_recebimento = models.FloatField(null=True, blank=True)
    perda_despolpamento = models.FloatField(null=True, blank=True)
    perda_ensave = models.FloatField(null=True, blank=True)
    perda_expedicao = models.FloatField(null=True, blank=True)

    # Custo

    preco_medio = models.FloatField(null=True, blank=True)
    ggf = models.FloatField(null=True, blank=True)

    # Registro

    data_relatorio = models.DateField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True) 

    
    class Meta:
        ordering = ['-created_at']
