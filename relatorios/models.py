from django.db import models

class RelatorioGerado(models.Model):
    data_relatorio = models.DateField()  # Data referente aos registros
    criado_em = models.DateTimeField(auto_now_add=True)
    arquivo = models.FileField(upload_to="relatorios/")  # salva o PDF em media/relatorios/

    def __str__(self):
        return f"Relatório {self.data_relatorio} - {self.criado_em.strftime('%d/%m/%Y %H:%M')}"