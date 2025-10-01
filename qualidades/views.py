from django.views.generic import ListView, DeleteView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.db.models.functions import TruncDate
from django.views import View
from datetime import datetime


from qualidades.models import Qualidade
from qualidades.forms import QualidadeFormSet


class QualidadeListView(ListView):
    model = Qualidade
    template_name = 'qualidade/list.html'
    context_object_name = 'qualidades'
    paginate_by = 15

    def get_queryset(self):
        # pega todos os caminhões que têm data_relatorio preenchida
        queryset = Qualidade.objects.exclude(data_relatorio__isnull=True)

        # ordena do mais recente para o mais antigo
        queryset = queryset.order_by('-data_relatorio', '-created_at')
        return queryset
    

class QualidadeCreateView(View):
    template_name = "qualidade/form.html"

    def get(self, request, *args, **kwargs):
        formset = QualidadeFormSet(queryset=Qualidade.objects.none())
        return render(request, self.template_name, {'formset': formset})

    def post(self, request, *args, **kwargs):
        formset = QualidadeFormSet(request.POST, queryset=Qualidade.objects.none())
        if formset.is_valid():
            formset.save()
            return redirect('qualidade-list')
        return render(request, self.template_name, {'formset': formset})

    
class QualidadeDetailView(ListView):
    model = Qualidade
    template_name = "qualidade/detail.html"
    context_object_name = "qualidades"
    paginate_by = 6

    def get_queryset(self):
        data_str = self.kwargs.get("data")  # data vem da URL
        try:
            # converte a string em date
            data = datetime.strptime(data_str, "%Y-%m-%d").date()
        except (TypeError, ValueError):
            # se inválida ou vazia, retorna queryset vazio
            return Qualidade.objects.none()
        
        # filtra pelos caminhões do dia selecionado
        return Qualidade.objects.filter(data_relatorio=data).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['data_relatorio'] = self.kwargs.get("data", "")
        return context
    

class QualidadeDeleteview(DeleteView):
    model = Qualidade
    template_name = 'qualidade/delete.html'
    success_url = reverse_lazy('qualidade-list')


def Qualidade_update(request, pk):
    # Obtém apenas o Qualidade específico pelo pk
    Qualidade_qs = Qualidade.objects.filter(pk=pk)

    if request.method == "POST":
        formset = QualidadeFormSet(request.POST, queryset=Qualidade_qs)
        if formset.is_valid():
            formset.save()
            return redirect('qualidade-list')
    else:
        formset = QualidadeFormSet(queryset=Qualidade_qs)

    return render(request, "qualidade/form.html", {
        "formset": formset,
        "data": Qualidade_qs.first().created_at.date() if Qualidade_qs.exists() else None
    })



