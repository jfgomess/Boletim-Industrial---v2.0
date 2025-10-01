from django.urls import path
from .views import CaminhaoListView, CaminhaoDetailView, CaminhaoDeleteview, CaminhaoMultiCreateView, caminhoes_update


urlpatterns = [

    path('truck/list/', CaminhaoListView.as_view(), name='caminhao-list'),
    path('truck/new', CaminhaoMultiCreateView.as_view(), name='caminhao-create'),
    path('truck/detail/<str:data>/', CaminhaoDetailView.as_view(), name='caminhao-detail'),
    path('truck/update/<int:pk>/', caminhoes_update, name='caminhao-update'),
    path('truck/delete/<int:pk>/', CaminhaoDeleteview.as_view(), name='caminhao-delete'),

]