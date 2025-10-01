from django import forms
from django.forms import modelformset_factory
from producoes.models import Producoe


class ProducoeModelForm(forms.ModelForm):
    class Meta:
        model = Producoe
        fields = ['data_relatorio','produto','producoe11', 'producoe12', 'producoe13', 'producoe14']

        widgets = {

            'data_relatorio' : forms.NumberInput(attrs={'class' : 'form-control', 'type' : 'date'}),
            'produto': forms.Select(attrs={'class': 'form-select'}),
            'producoe11' : forms.NumberInput(attrs={'class' : 'form-control'}),
            'producoe12' : forms.NumberInput(attrs={'class': 'form-control'}),
            'producoe13' : forms.NumberInput(attrs={'class': 'form-control'}),
            'producoe14' : forms.NumberInput(attrs={'class': 'form-control'}),
        }

        labels = {

            'data_relatorio' : 'Selecionar Data',
            'produto' : 'Produtos',
            'producoe11' : 'Sólido 11%',
            'producoe12' : 'Sólido 12%',
            'producoe13' : 'Sólido 13%',
            'producoe14' : 'Sólido 14%',
        }


# AQUI criamos o formset
ProducoeFormSet = modelformset_factory(
    Producoe,
    form=ProducoeModelForm,
    extra=1,        # quantidade inicial de formulários vazios
    can_delete=True # permite excluir formulários
)