from django import forms
from django.forms import modelformset_factory
from paradasemotivos.models import Paradas


class ParadaModelForm(forms.ModelForm):
    class Meta:

        model = Paradas
        fields = ['data_relatorio','produto','texto']
        widgets = {

            'data_relatorio' : forms.DateInput(attrs={'class' : 'form-control', 'type' : 'date'}),
            'produto': forms.Select(attrs={'class': 'form-select'}),
            'texto' : forms.Textarea(attrs={'class' : 'form-control', 'rows' : '3'}),

        }

        labels = {

            'data_relatorio' : 'Selecione Data',
            'produto' : 'Produto',
            'texto' : 'Paradas e Motivos',
        }


ParadasFormSet = modelformset_factory(
    Paradas,
    form=ParadaModelForm,
    extra=1,
    can_delete=True
)