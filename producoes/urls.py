from django.urls import path
from .views import producoe_update, ProducoeCreateView, ProducoeDeleteview, ProducoeDetailView, ProducoeListView


urlpatterns = [

    path('producoes/list/', ProducoeListView.as_view(), name='producoes-list'),
    path('producoes/novo/', ProducoeCreateView.as_view(), name='producoes-create'),
    path('producoes/detail/<str:data>/', ProducoeDetailView.as_view(), name='producoes-detail'),
    path('producoes/update/<int:pk>/', producoe_update, name='producoes-update'),
    path('producoes/delete/<int:pk>/', ProducoeDeleteview.as_view(), name='producoes-delete'),
    
]