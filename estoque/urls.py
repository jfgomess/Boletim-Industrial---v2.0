from django.urls import path
from .views import EstoqueDeleteview, EstoqueDetailView, EstoqueListView, EstoqueCreateView, estoque_update


urlpatterns = [

    path('estoque/list/', EstoqueListView.as_view(), name='estoque-list'),
    path('estoque/new/', EstoqueCreateView.as_view(), name='estoque-create'),
    path('estoque/detail/<str:data>/', EstoqueDetailView.as_view(), name='estoque-detail'),
    path('estoque/update/<int:pk>/', estoque_update, name='estoque-update'),
    path('estoque/delete/<int:pk>/', EstoqueDeleteview.as_view(), name='estoque-delete'),

]