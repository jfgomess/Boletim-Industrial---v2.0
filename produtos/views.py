from django.shortcuts import render
from django.views.generic import ListView, DeleteView, UpdateView, CreateView
from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.db.models.functions import TruncDate
from django.views import View
from datetime import datetime


from produtos.models import Produto
from produtos.forms import  ProdutoModelForm


class ProdutoListView(ListView):
    model = Produto
    template_name = 'produtos/list.html'
    context_object_name = 'produtos'
    paginate_by = 15

    def get_queryset(self):
        queryset = Produto.objects.exclude(data_relatorio__isnull=True)
        queryset = queryset.order_by('-data_relatorio','-created_at')
        return queryset


class ProdutoCreateView(CreateView):
    model = Produto
    template_name = 'produtos/form.html'
    form_class = ProdutoModelForm
    success_url = reverse_lazy('produtos-list')


class ProdutoDetailView(ListView):
    model = Produto
    template_name = "produtos/detail.html"
    context_object_name = "produtos"
    paginate_by = 6

    def get_queryset(self):
        data_str = self.kwargs.get("data")
        try:
            data = datetime.strptime(data_str, "%Y-%m-%d").date()
        except (TypeError, ValueError):
            return Produto.objects.none()

        return Produto.objects.filter(data_relatorio=data).order_by("-created_at")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['data_relatorio'] = self.kwargs.get("data", "")
        return context


class ProdutoDeleteView(DeleteView):
    model = Produto
    template_name = 'produtos/delete.html'
    success_url = reverse_lazy('produtos-list')


class ProdutoUpdateView(UpdateView):
    model = Produto
    template_name = 'produtos/form.html'
    form_class = ProdutoModelForm
    success_url = reverse_lazy('produtos-list')

