from django.shortcuts import render
from django.views.generic import ListView, DeleteView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.db.models.functions import TruncDate
from django.views import View
from datetime import datetime


from producoes.models import Producoe
from producoes.forms import ProducoeFormSet


class ProducoeListView(ListView):
    model = Producoe
    template_name = 'producoes/list.html'
    context_object_name = 'producoes'
    paginate_by = 15

    def get_queryset(self):
        # pega todos os caminhões que têm data_relatorio preenchida
        queryset = Producoe.objects.exclude(data_relatorio__isnull=True)

        # ordena do mais recente para o mais antigo
        queryset = queryset.order_by('-data_relatorio', '-created_at')
        return queryset
    

class ProducoeCreateView(View):
    template_name = "producoes/form.html"

    def get(self, request, *args, **kwargs):
        formset = ProducoeFormSet(queryset=Producoe.objects.none())
        return render(request, self.template_name, {'formset': formset})

    def post(self, request, *args, **kwargs):
        formset = ProducoeFormSet(request.POST, queryset=Producoe.objects.none())
        if formset.is_valid():
            formset.save()
            return redirect('producoes-list')
        return render(request, self.template_name, {'formset': formset})

    
class ProducoeDetailView(ListView):
    model = Producoe
    template_name = "producoes/detail.html"
    context_object_name = "producoes"
    paginate_by = 6

    def get_queryset(self):
        data_str = self.kwargs.get("data")  # data vem da URL
        try:
            # converte a string em date
            data = datetime.strptime(data_str, "%Y-%m-%d").date()
        except (TypeError, ValueError):
            # se inválida ou vazia, retorna queryset vazio
            return Producoe.objects.none()
        
        # filtra pelos caminhões do dia selecionado
        return Producoe.objects.filter(data_relatorio=data).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['data_relatorio'] = self.kwargs.get("data", "")
        return context
    

class ProducoeDeleteview(DeleteView):
    model = Producoe
    template_name = 'producoe/delete.html'
    success_url = reverse_lazy('producoes-list')


def producoe_update(request, pk):
    # Obtém apenas o Produções específico pelo pk
    producoe_qs = Producoe.objects.filter(pk=pk)

    if request.method == "POST":
        formset = ProducoeFormSet(request.POST, queryset=producoe_qs)
        if formset.is_valid():
            formset.save()
            return redirect('producoes-list')
    else:
        formset = ProducoeFormSet(queryset=producoe_qs)

    return render(request, "producoes/form.html", {
        "formset": formset,
        "data": producoe_qs.first().created_at.date() if producoe_qs.exists() else None
    })



