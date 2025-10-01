from django import forms
from django.forms import modelformset_factory
from estoque.models import Estoque 


class EstoqueModelForm(forms.ModelForm):
    class Meta:
        model = Estoque
        fields = ['data_relatorio','produto','valor_estoque']

        widgets = {

            'data_relatorio' : forms.DateInput(attrs={'class' : 'form-control', 'type' : 'date'}),
            'produto': forms.Select(attrs={'class': 'form-select'}),
            'valor_estoque' : forms.NumberInput(attrs={'class' : 'form-control'}),
        
        }

        labels = {

            'data_relatorio' : 'Selecione Data',
            'produto' : 'Produtos',
            'valor_estoque' : 'Volume',
        
        }


# AQUI criamos o formset
EstoqueFormSet = modelformset_factory(
    Estoque,
    form=EstoqueModelForm,
    extra=1,        # quantidade inicial de formulários vazios
    can_delete=True # permite excluir formulários
)