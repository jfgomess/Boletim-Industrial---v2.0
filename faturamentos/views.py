from django.shortcuts import render, redirect
from django.views.generic import ListView, DeleteView
from django.urls import reverse_lazy
from django.db.models.functions import TruncDate
from django.views import View
from datetime import datetime

from faturamentos.models import Faturamento
from faturamentos.forms import FaturamentoFormSet


class FaturamentoListView(ListView):
    model = Faturamento
    template_name = 'comercializacao/list.html'
    context_object_name = 'comercializacoes'
    paginate_by = 15

    def get_queryset(self):
        # pega todos os caminhões que têm data_relatorio preenchida
        queryset = Faturamento.objects.exclude(data_relatorio__isnull=True)

        # ordena do mais recente para o mais antigo
        queryset = queryset.order_by('-data_relatorio', '-created_at')
        return queryset
    

class FaturamentoCreateView(View):
    template_name = "comercializacao/form.html"

    def get(self, request, *args, **kwargs):
        formset = FaturamentoFormSet(queryset=Faturamento.objects.none())
        return render(request, self.template_name, {'formset': formset})

    def post(self, request, *args, **kwargs):
        formset = FaturamentoFormSet(request.POST, queryset=Faturamento.objects.none())
        if formset.is_valid():
            formset.save()
            return redirect('comercializacao-list')
        return render(request, self.template_name, {'formset': formset})
    

class FaturamentoDetailView(ListView):
    model = Faturamento
    template_name = "comercializacao/detail.html"
    context_object_name = "comercializacoes"
    paginate_by = 6

    def get_queryset(self):
        data_str = self.kwargs.get("data")  # data vem da URL
        try:
            # converte a string em date
            data = datetime.strptime(data_str, "%Y-%m-%d").date()
        except (TypeError, ValueError):
            # se inválida ou vazia, retorna queryset vazio
            return Faturamento.objects.none()
        
        # filtra pelos caminhões do dia selecionado
        return Faturamento.objects.filter(data_relatorio=data).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['data_relatorio'] = self.kwargs.get("data", "")
        return context
    

class FaturamentoDeleteview(DeleteView):
    model = Faturamento
    template_name = 'comercializacao/delete.html'
    success_url = reverse_lazy('comercializacao-list')


def faturamento_update(request, pk):
    # Obtém apenas o Faturamento específico pelo pk
    faturamento = Faturamento.objects.filter(pk=pk)

    if request.method == "POST":
        formset = FaturamentoFormSet(request.POST, queryset=faturamento)
        if formset.is_valid():
            formset.save()
            return redirect('comercializacao-list')
    else:
        formset = FaturamentoFormSet(queryset=faturamento)

    return render(request, "comercializacao/form.html", {
        "formset": formset,
        "data": faturamento.first().created_at.date() if faturamento.exists() else None
    })
