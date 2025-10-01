from django.shortcuts import render, redirect
from django.views.generic import ListView, DeleteView
from django.urls import reverse_lazy
from django.db.models.functions import TruncDate
from django.views import View
from datetime import datetime

from .models import Paradas
from .forms import ParadasFormSet


class ParadasListView(ListView):
    model = Paradas
    template_name = 'paradas/list.html'
    context_object_name = 'paradas'
    paginate_by = 15

    def get_queryset(self):
        queryset = Paradas.objects.exclude(data_relatorio__isnull=True)

        queryset = queryset.order_by('-data_relatorio','-created_at')

        return queryset
    

class ParadasCreateView(View):
    template_name = 'paradas/form.html'

    def get(self, request, *args, **kwargs):
        formset = ParadasFormSet(queryset=Paradas.objects.none())
        return render(request, self.template_name, {'formset': formset})
    
    def post(self, request, *args, **kwargs):
        formset = ParadasFormSet(request.POST, queryset=Paradas.objects.none())
        if formset.is_valid():
            formset.save()
            return redirect('paradas-list')
        return render(request, self.template_name, {'formset' : formset})
    

class ParadasDetailView(ListView):
    model = Paradas
    template_name = 'paradas/detail.html'
    context_object_name = 'paradas'
    paginate_by = 6


    def get_queryset(self):
        data_str = self.kwargs.get("data")  # data vem da URL
        try:
            # converte a string em date
            data = datetime.strptime(data_str, "%Y-%m-%d").date()
        except (TypeError, ValueError):
            # se inválida ou vazia, retorna queryset vazio
            return Paradas.objects.none()
        
        # filtra pelos caminhões do dia selecionado
        return Paradas.objects.filter(data_relatorio=data).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['data_relatorio'] = self.kwargs.get("data", "")
        return context


class ParadasDeleteView(DeleteView):
    model = Paradas
    template_name = 'paradas/delete.html'
    success_url = reverse_lazy('paradas-list')


def paradas_update(request, pk):

    paradas = Paradas.objects.filter(pk=pk)

    if request.method == 'POST':
        formset = ParadasFormSet(queryset=paradas)
        formset.save()
        return redirect('paradas-list')
    
    else:
        formset = ParadasFormSet(queryset=paradas)

    return render(request, 'paradas/form.html', {
        'formset' : formset,
        'data' : paradas.first().created_at.date() if paradas.exists() else None
    })
