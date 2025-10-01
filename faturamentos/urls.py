from django.urls import path
from .views import faturamento_update, FaturamentoCreateView, FaturamentoDeleteview, FaturamentoDetailView, FaturamentoListView


urlpatterns = [

    path('comercio/list/', FaturamentoListView.as_view(), name='comercializacao-list'),
    path('comercio/novo/', FaturamentoCreateView.as_view(), name='comercializacao-create'),
    path('comercio/detail/<str:data>/', FaturamentoDetailView.as_view(), name='comercializacao-detail'),
    path('comercio/update/<int:pk>/', faturamento_update, name='comercializacao-update'),
    path('comercio/delete/<int:pk>/', FaturamentoDeleteview.as_view(), name='comercializacao-delete'),

]