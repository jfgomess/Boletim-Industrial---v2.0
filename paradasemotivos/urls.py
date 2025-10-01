from django.urls import path
from paradasemotivos.views import paradas_update, ParadasCreateView, ParadasDeleteView, ParadasDetailView, ParadasListView

urlpatterns = [

    path('paradas/list/', ParadasListView.as_view(), name='paradas-list'),
    path('paradas/novo/', ParadasCreateView.as_view(), name='paradas-create'),
    path('paradas/detail/<str:data>/', ParadasDetailView.as_view(), name='paradas-detail'),
    path('paradas/update/<int:pk>/', paradas_update, name='paradas-update'),
    path('paradas/detele/<int:pk>/', ParadasDeleteView.as_view(), name='paradas-delete'),
    
]