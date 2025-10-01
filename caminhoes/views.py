from django.views.generic import ListView, DeleteView
from django.views import View
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.db.models.functions import TruncDate
from datetime import datetime

from caminhoes.models import Caminhao
from caminhoes.forms import CaminhaoFormSet


class CaminhaoListView(ListView):
    model = Caminhao
    template_name = 'caminhao/list.html'
    context_object_name = 'caminhoes'
    paginate_by = 15


    def get_queryset(self):
        # pega todos os caminhões que têm data_relatorio preenchida
        queryset = Caminhao.objects.exclude(data_relatorio__isnull=True)

        # ordena do mais recente para o mais antigo
        queryset = queryset.order_by('-data_relatorio', '-created_at')
        return queryset
    

class CaminhaoMultiCreateView(View):
    template_name = "caminhao/form.html"

    def get(self, request, *args, **kwargs):
        formset = CaminhaoFormSet(queryset=Caminhao.objects.none())
        return render(request, self.template_name, {'formset': formset})

    def post(self, request, *args, **kwargs):
        formset = CaminhaoFormSet(request.POST, queryset=Caminhao.objects.none())
        if formset.is_valid():
            formset.save()
            return redirect('caminhao-list')
        return render(request, self.template_name, {'formset': formset})


class CaminhaoDetailView(ListView):
    model = Caminhao
    template_name = "caminhao/detail.html"
    context_object_name = "caminhoes"
    paginate_by = 6

    def get_queryset(self):
        data_str = self.kwargs.get("data")  # data vem da URL
        try:
            # converte a string em date
            data = datetime.strptime(data_str, "%Y-%m-%d").date()
        except (TypeError, ValueError):
            # se inválida ou vazia, retorna queryset vazio
            return Caminhao.objects.none()
        
        # filtra pelos caminhões do dia selecionado
        return Caminhao.objects.filter(data_relatorio=data).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['data_relatorio'] = self.kwargs.get("data", "")
        return context


class CaminhaoDeleteview(DeleteView):
    model = Caminhao
    template_name = 'caminhao/delete.html'
    success_url = reverse_lazy('caminhao-list')


def caminhoes_update(request, pk):
     # Obtém apenas o caminhão específico pelo pk
    caminhao = Caminhao.objects.filter(pk=pk)

    if request.method == "POST":
        formset = CaminhaoFormSet(request.POST, queryset=caminhao)
        if formset.is_valid():
            formset.save()
            return redirect('caminhao-list')
    else:
        formset = CaminhaoFormSet(queryset=caminhao)

    return render(request, "caminhao/form.html", {
        "formset": formset,
        "data": caminhao.first().created_at.date() if caminhao.exists() else None
    })
    