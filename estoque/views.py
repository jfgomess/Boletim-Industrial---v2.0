from django.views.generic import ListView, DeleteView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.db.models.functions import TruncDate
from django.views import View
from datetime import datetime


from estoque.models import Estoque
from estoque.forms import EstoqueModelForm, EstoqueFormSet


class EstoqueListView(ListView):
    model = Estoque
    template_name = 'estoque/list.html'
    context_object_name = 'estoques'
    paginate_by = 15

    def get_queryset(self):
        # pega todos os caminhões que têm data_relatorio preenchida
        queryset = Estoque.objects.exclude(data_relatorio__isnull=True)

        # ordena do mais recente para o mais antigo
        queryset = queryset.order_by('-data_relatorio', '-created_at')
        return queryset
    

class EstoqueCreateView(View):
    template_name = "estoque/form.html"

    def get(self, request, *args, **kwargs):
        formset = EstoqueFormSet(queryset=Estoque.objects.none())
        return render(request, self.template_name, {'formset': formset})

    def post(self, request, *args, **kwargs):
        formset = EstoqueFormSet(request.POST, queryset=Estoque.objects.none())
        if formset.is_valid():
            formset.save()
            return redirect('estoque-list')
        return render(request, self.template_name, {'formset': formset})

    
class EstoqueDetailView(ListView):
    model = Estoque
    template_name = "estoque/detail.html"
    context_object_name = "estoques"
    paginate_by = 6

    def get_queryset(self):
        data_str = self.kwargs.get("data")  # data vem da URL
        try:
            # converte a string em date
            data = datetime.strptime(data_str, "%Y-%m-%d").date()
        except (TypeError, ValueError):
            # se inválida ou vazia, retorna queryset vazio
            return Estoque.objects.none()
        
        # filtra pelos caminhões do dia selecionado
        return Estoque.objects.filter(data_relatorio=data).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['data_relatorio'] = self.kwargs.get("data", "")
        return context
    

class EstoqueDeleteview(DeleteView):
    model = Estoque
    template_name = 'estoque/delete.html'
    success_url = reverse_lazy('estoque-list')


def estoque_update(request, pk):
    # Obtém apenas o Estoque específico pelo pk
    estoque_qs = Estoque.objects.filter(pk=pk)

    if request.method == "POST":
        formset = EstoqueFormSet(request.POST, queryset=estoque_qs)
        if formset.is_valid():
            formset.save()
            return redirect('estoque-list')
    else:
        formset = EstoqueFormSet(queryset=estoque_qs)

    return render(request, "estoque/form.html", {
        "formset": formset,
        "data": estoque_qs.first().created_at.date() if estoque_qs.exists() else None
    })



