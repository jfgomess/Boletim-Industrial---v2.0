from django.urls import path
from qualidades.views import Qualidade_update, QualidadeCreateView, QualidadeDeleteview, QualidadeDetailView, QualidadeListView


urlpatterns = [

    path('qualidade/list/', QualidadeListView.as_view(), name='qualidade-list'),
    path('qualidade/novo/', QualidadeCreateView.as_view(), name='qualidade-create'),
    path('qualidade/detail/<str:data>/', QualidadeDetailView.as_view(), name='qualidade-detail'),
    path('qualidade/update/<int:pk>/', Qualidade_update, name='qualidade-update'),
    path('qualidade/delete/<int:pk>/', QualidadeDeleteview.as_view(), name='qualidade-delete'),
    
]