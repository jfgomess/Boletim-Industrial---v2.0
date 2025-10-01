from django import forms
from django.forms import modelformset_factory
from produtos.models import Produto


class ProdutoModelForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = [

                  'data_relatorio', 'preco_medio', 'ggf','fruto_lzeppone', 'fruto_belofruto', 
                  'fruto_amapa', 'fruto_tapajos', 'fruto_organico', 'fruto_convencional', 'total_frutoprocessado', 'total_frutopolpa',
                  'total_frutomix', 'efetiva_processamento', 'perdidas_processamento', 'aprov_tempo_industrial', 'aprov_tempo_geral',
                  'falta_fruto', 'falta_fruto_recebimento', 'falta_fruto_envase', 'falta_fruto_expedicao', 'caroco_molhado', 'caroco_seco',
                  'hora_saida', 'hora_chegada', 'hora_inicio_producao', 'perda_recebimento', 'perda_despolpamento', 'perda_ensave', 'perda_expedicao',
                
                ]

        widgets = {

            'data_relatorio' : forms.DateInput(attrs={'class' : 'form-control', 'type' : 'date'}),

            #'produto' : forms.Select(attrs={'class' : 'form-control'}),
            #'solido11' : forms.NumberInput(attrs={'class' : 'form-control'}),
            #'solido12' : forms.NumberInput(attrs={'class' : 'form-control'}),
            #'solido13' : forms.NumberInput(attrs={'class' : 'form-control'}),
            #'solido14' : forms.NumberInput(attrs={'class' : 'form-control'}),

            'preco_medio' : forms.NumberInput(attrs={'class' : 'form-control', 'step' : '0.01'}),
            'ggf' : forms.NumberInput(attrs={'class' : 'form-control', 'step' : '0.01'}),

            'fruto_lzeppone' : forms.NumberInput(attrs={'class' : 'form-control'}),
            'fruto_belofruto' : forms.NumberInput(attrs={'class' : 'form-control'}),
            'fruto_amapa' : forms.NumberInput(attrs={'class' : 'form-control'}),
            'fruto_tapajos' : forms.NumberInput(attrs={'class' : 'form-control'}),
            'fruto_organico' : forms.NumberInput(attrs={'class' : 'form-control'}),
            'fruto_convencional' : forms.NumberInput(attrs={'class' : 'form-control'}),

            'total_frutoprocessado' : forms.NumberInput(attrs={'class' : 'form-control'}),
            'total_frutopolpa' : forms.NumberInput(attrs={'class' : 'form-control'}),
            'total_frutomix' : forms.NumberInput(attrs={'class' : 'form-control'}),

            'efetiva_processamento' : forms.TimeInput(format='%H:%M', attrs={'class': 'form-control', 'placeholder': 'HH:MM'}),
            'perdidas_processamento' : forms.TimeInput(format='%H:%M', attrs={'class': 'form-control', 'placeholder': 'HH:MM'}),
            'aprov_tempo_industrial' : forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'aprov_tempo_geral' : forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),

            'falta_fruto' : forms.TimeInput(format='%H:%M', attrs={'class': 'form-control', 'placeholder': 'HH:MM'}),
            'falta_fruto_recebimento' : forms.TimeInput(format='%H:%M', attrs={'class': 'form-control', 'placeholder': 'HH:MM'}),
            'falta_fruto_envase' : forms.TimeInput(format='%H:%M', attrs={'class': 'form-control', 'placeholder': 'HH:MM'}),
            'falta_fruto_expedicao' : forms.TimeInput(format='%H:%M', attrs={'class': 'form-control', 'placeholder': 'HH:MM'}),

            'caroco_molhado' : forms.NumberInput(attrs={'class' : 'form-control'}),
            'caroco_seco' : forms.NumberInput(attrs={'class' : 'form-control'}),

            'hora_saida' : forms.TimeInput(format='%H:%M', attrs={'class': 'form-control', 'placeholder': 'HH:MM'}),
            'hora_chegada' : forms.TimeInput(format='%H:%M', attrs={'class': 'form-control', 'placeholder': 'HH:MM'}),
            'hora_inicio_producao' : forms.TimeInput(format='%H:%M', attrs={'class': 'form-control', 'placeholder': 'HH:MM'}),

            'perda_recebimento' : forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'perda_despolpamento' : forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'perda_ensave' : forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'perda_expedicao' : forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),

        }

        labels = {

            'data_relatorio' : 'Selecione Data',
            
            #'produto': 'Produto',
            #'solido11': 'Sólidos 11%',
            #'solido12': 'Sólidos 12%',
            #'solido13': 'Sólidos 13%',
            #'solido14': 'Sólidos 14%',

            'preco_medio' : 'Preço Médio da Lata (R$)',
            'ggf' : 'Índice Diário (R$)',

            'fruto_lzeppone': 'Fruto Lzeppone (KG)',
            'fruto_belofruto': 'Fruto Belo Fruto (KG)',
            'fruto_amapa': 'Fruto Amapá (KG)',
            'fruto_tapajos': 'Fruto Tapajós (KG)',
            'fruto_organico': 'Fruto Orgânico (KG)',
            'fruto_convencional': 'Fruto Convencional (KG)',

            'total_frutoprocessado': 'Total Fruto Processado (KG)',
            'total_frutopolpa': 'Total Fruto Polpa (KG)',
            'total_frutomix': 'Total Fruto Mix (KG)',

            'efetiva_processamento': 'Efetiva de Processamento (H)',
            'perdidas_processamento': 'Perdas de Processamento (H)',
            'aprov_tempo_industrial': 'Aproveitamento Tempo Industrial (%)',
            'aprov_tempo_geral': 'Aproveitamento Tempo Geral (%)',

            'falta_fruto': 'Falta de Fruto (H)',
            'falta_fruto_recebimento': 'Falta de Fruto no Recebimento (H)',
            'falta_fruto_envase': 'Falta de Fruto no Envase (H)',
            'falta_fruto_expedicao': 'Falta de Fruto na Expedição (H)',

            'caroco_molhado': 'Caroço Molhado (M³)',
            'caroco_seco': 'Caroço Seco (M³)',

            'hora_saida': 'Hora de Saída (H)',
            'hora_chegada': 'Hora de Chegada (H)',
            'hora_inicio_producao': 'Hora Início da Produção (H)',

            'perda_recebimento': 'Perda no Recebimento (%)',
            'perda_despolpamento': 'Perda no Despolpamento (%)',
            'perda_ensave': 'Perda no Envase (%)',
            'perda_expedicao': 'Perda na Expedição (%)',

        }

        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            time_fields = [
                'efetiva_processamento', 'perdidas_processamento',
                'falta_fruto', 'falta_fruto_recebimento',
                'falta_fruto_envase', 'falta_fruto_expedicao',
                'hora_saida', 'hora_chegada', 'hora_inicio_producao'
            ]
            for field in time_fields:
                if field in self.fields:
                    self.fields[field].input_formats = ['%H:%M']
"""
ProdutoFormSet = modelformset_factory(
    Produto,
    form=ProdutoModelForm,
    extra=1,
    can_delete=True
)
"""