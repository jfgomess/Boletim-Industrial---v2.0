from django import forms
from django.forms import modelformset_factory
from .models import Qualidade  


class QualidadeModelForm(forms.ModelForm):
    class Meta:
        model = Qualidade
        fields = [
            "data_relatorio",
            "produto",
            "ecoli",
            "bolor_levedura",
            "staphy",
            "enterobacteria",
            "pasteurizado",
            "solido",
            "ph",
            "borra",
            "brix",
            "acidez",
            "data_relatorio",
        ]

        widgets = {

            "data_relatorio" : forms.DateInput(attrs={"class" : "form-control", "type" : "date"}),
            "produto": forms.Select(attrs={"class": "form-select"}),
            "ecoli": forms.TextInput(attrs={"class": "form-control"}),
            "bolor_levedura": forms.TextInput(attrs={"class": "form-control"}),
            "staphy": forms.TextInput(attrs={"class": "form-control"}),
            "enterobacteria": forms.TextInput(attrs={"class": "form-control"}),
            "pasteurizado": forms.CheckboxInput(attrs={"class": "form-check-input"}),
            "solido": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "ph": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "borra": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "brix": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "acidez": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "data_relatorio": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
        }

        labels = {
            
            "data_relatorio" : "Selecione Data",
            "produto": "Produto",
            "ecoli": "E. Coli",
            "bolor_levedura": "Bolor e Levedura",
            "staphy": "Staphylococcus",
            "enterobacteria": "Enterobactérias",
            "pausterizado": "Produto Pasteurizado",
            "solido": "Sólidos (%)",
            "ph": "pH",
            "borra": "Borra (%)",
            "brix": "Brix (°Bx)",
            "acidez" : "Acidez",
            "data_relatorio": "Data do Relatório",
        }

        

# AQUI criamos o formset
QualidadeFormSet = modelformset_factory(
    Qualidade,
    form=QualidadeModelForm,
    extra=1,        # quantidade inicial de formulários vazios
    can_delete=True # permite excluir formulários
)