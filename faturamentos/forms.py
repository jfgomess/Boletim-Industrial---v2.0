from django import forms
from django.forms import modelformset_factory
from faturamentos.models import Faturamento 


class FaturamentoModelForm(forms.ModelForm):
    class Meta:
        model = Faturamento
        fields = ['data_relatorio','produto','valor_comercial']

        widgets = {

            'data_relatorio' : forms.DateInput(attrs={'class' : 'form-control', 'type' : 'date'}),
            'produto': forms.Select(attrs={'class': 'form-select'}),
            'valor_comercial' : forms.NumberInput(attrs={'class' : 'form-control'}),
            
        }

        labels = {

            'data_relatorio' : 'Selecionar Data',
            'produto' : 'Produtos',
            'valor_comercial' : 'Volume',
        
        }


# AQUI criamos o formset
FaturamentoFormSet = modelformset_factory(
    Faturamento,
    form=FaturamentoModelForm,
    extra=1,        # quantidade inicial de formulários vazios
    can_delete=True # permite excluir formulários
)