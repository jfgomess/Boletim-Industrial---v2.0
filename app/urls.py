from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from .views import HomeView
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', HomeView.as_view(), name='home'),
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
    
    path('', include('caminhoes.urls')),
    path('', include('estoque.urls')),
    path('', include('faturamentos.urls')),
    path('', include('paradasemotivos.urls')),
    path('', include('produtos.urls')),
    path('', include('producoes.urls')),
    path('', include('qualidades.urls')),
    path('', include('rendimentos.urls')),

    path('relatorios/', include('relatorios.urls')),
    
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)