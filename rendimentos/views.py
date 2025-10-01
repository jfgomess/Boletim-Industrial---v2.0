from django.views.generic import ListView, DeleteView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.db.models.functions import TruncDate
from django.views import View
from datetime import datetime


from rendimentos.models import Rendimento
from rendimentos.forms import RendimentoFormSet


class RendimentoListView(ListView):
    model = Rendimento
    template_name = 'rendimento/list.html'
    context_object_name = 'rendimentos'
    paginate_by = 15

    def get_queryset(self):
        # pega todos os caminhões que têm data_relatorio preenchida
        queryset = Rendimento.objects.exclude(data_relatorio__isnull=True)

        # ordena do mais recente para o mais antigo
        queryset = queryset.order_by('-data_relatorio', '-created_at')
        return queryset
    

class RendimentoCreateView(View):
    template_name = "rendimento/form.html"

    def get(self, request, *args, **kwargs):
        formset = RendimentoFormSet(queryset=Rendimento.objects.none())
        return render(request, self.template_name, {'formset': formset})

    def post(self, request, *args, **kwargs):
        formset = RendimentoFormSet(request.POST, queryset=Rendimento.objects.none())
        if formset.is_valid():
            formset.save()
            return redirect('rendimento-list')
        return render(request, self.template_name, {'formset': formset})

    
class RendimentoDetailView(ListView):
    model = Rendimento
    template_name = "rendimento/detail.html"
    context_object_name = "rendimentos"
    paginate_by = 6

    def get_queryset(self):
        data_str = self.kwargs.get("data")  # data vem da URL
        try:
            # converte a string em date
            data = datetime.strptime(data_str, "%Y-%m-%d").date()
        except (TypeError, ValueError):
            # se inválida ou vazia, retorna queryset vazio
            return Rendimento.objects.none()
        
        # filtra pelos caminhões do dia selecionado
        return Rendimento.objects.filter(data_relatorio=data).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['data_relatorio'] = self.kwargs.get("data", "")
        return context
    

class RendimentoDeleteview(DeleteView):
    model = Rendimento
    template_name = 'rendimento/delete.html'
    success_url = reverse_lazy('rendimento-list')


def Rendimento_update(request, pk):
    # Obtém apenas o Rendimento específico pelo pk
    rendimento_qs = Rendimento.objects.filter(pk=pk)

    if request.method == "POST":
        formset = RendimentoFormSet(request.POST, queryset=rendimento_qs)
        if formset.is_valid():
            formset.save()
            return redirect('rendimento-list')
    else:
        formset = RendimentoFormSet(queryset=rendimento_qs)

    return render(request, "rendimento/form.html", {
        "formset": formset,
        "data": rendimento_qs.first().created_at.date() if rendimento_qs.exists() else None
    })



