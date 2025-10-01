from django.urls import path
from produtos.views import ProdutoUpdateView, ProdutoCreateView, ProdutoDetailView, ProdutoListView, ProdutoDeleteView


urlpatterns = [

    path('entradadefruto/list/', ProdutoListView.as_view(), name='produtos-list'),
    path('entradadefruto/novo/', ProdutoCreateView.as_view(), name='produtos-create'),
    path('entradadefruto/detail/<str:data>/', ProdutoDetailView.as_view(), name='produtos-detail'),
    path('entradadefruto/update/<int:pk>/', ProdutoUpdateView.as_view(), name='produtos-update'),
    path('entradadefruto/delete/<int:pk>/', ProdutoDeleteView.as_view(), name='produtos-delete'),

]