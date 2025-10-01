from django import forms
from django.forms import modelformset_factory
from rendimentos.models import Rendimento


class RendimentoModelForm(forms.ModelForm):
    class Meta:
        model = Rendimento
        fields = ['data_relatorio', 'recebimento', 'despolpamento', 'envase', 'expedicao']
        widgets = {

            'data_relatorio' : forms.DateInput(attrs={'class' : 'form-control', 'type' : 'date'}),
            'recebimento' : forms.NumberInput(attrs={'class' : 'form-control', 'step' : '0.01'}),
            'despolpamento' : forms.NumberInput(attrs={'class' : 'form-control', 'step' : '0.01'}),
            'envase' : forms.NumberInput(attrs={'class' : 'form-control', 'step' : '0.01'}),
            'expedicao' : forms.NumberInput(attrs={'class' : 'form-control', 'step' : '0.01'}),

        }

        labels = {

            'data_relatorio' : 'Selecione Data',
            'recebimento' : 'Recebimento',
            'despolpamento' : 'Despolpamento',
            'envase' : 'Envase',
            'expedicao' : 'Expedição',
        }

RendimentoFormSet = modelformset_factory(
    Rendimento,
    form=RendimentoModelForm,
    extra=1,
    can_delete=True,
)