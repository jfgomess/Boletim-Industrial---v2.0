from django.urls import path
from rendimentos.views import Rendimento_update, RendimentoCreateView, RendimentoDeleteview, RendimentoDetailView, RendimentoListView


urlpatterns = [

    path('rendimento/list/', RendimentoListView.as_view(), name='rendimento-list'),
    path('rendimento/novo/', RendimentoCreateView.as_view(), name='rendimento-create'),
    path('rendimento/detail/<str:data>/', RendimentoDetailView.as_view(), name='rendimento-detail'),
    path('rendimento/update/<int:pk>/', Rendimento_update, name='rendimento-update'),
    path('rendimento/delete/<int:pk>/', RendimentoDeleteview.as_view(), name='rendimento-delete'),

]