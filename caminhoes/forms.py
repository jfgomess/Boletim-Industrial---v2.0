from django import forms
from django.forms import modelformset_factory
from caminhoes.models import Caminhao


class CaminhaoModelForm(forms.ModelForm):
    class Meta:
        model = Caminhao
        fields = ['data_relatorio','fornecedor','placa', 'hora_saida_fornecedor', 'hora_chegada_empresa']
        widgets = {
            
            'data_relatorio' : forms.DateInput(attrs={'class' : 'form-control', 'type' : 'date'}),
            'fornecedor' : forms.TextInput(attrs={'class' : 'form-control'}),
            'placa': forms.TextInput(attrs={'class': 'form-control'}),
            'hora_saida_fornecedor': forms.TimeInput(format='%H:%M', attrs={'class': 'form-control', 'placeholder': 'HH:MM'}),
            'hora_chegada_empresa': forms.TimeInput(format='%H:%M', attrs={'class': 'form-control', 'placeholder': 'HH:MM'}),
        }
        labels = {

            'data_relatorio' : 'Selecionar Data',
            'fornecedor' : 'Fornecedor',
            'placa': 'Nº Placa',
            'hora_saida_fornecedor': 'Hora de saída do fornecedor',
            'hora_chegada_empresa': 'Hora de chegada na indústria',
        }


# AQUI criamos o formset
CaminhaoFormSet = modelformset_factory(
    Caminhao,
    form=CaminhaoModelForm,
    extra=1,        # quantidade inicial de formulários vazios
    can_delete=True # permite excluir formulários
)
