from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

from relatorios.models import RelatorioGerado

class HomeView(LoginRequiredMixin, TemplateView):
    template_name = 'home.html'


    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        relatorios = RelatorioGerado.objects.all().order_by("-data_relatorio")
        data_filtro = self.request.GET.get("data")
        if data_filtro:
            relatorios = relatorios.filter(data_relatorio=data_filtro)
        context['relatorios'] = relatorios
        return context
    
