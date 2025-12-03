from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic.base import RedirectView 

urlpatterns = [
    path('', RedirectView.as_view(url='/usuario/auth/', permanent=False)),


    path('admin/', admin.site.urls),
    path('usuario/', include('usuario.urls')),
    path('gestao/', include('gestao.urls')),
    path('arquivos/', include('arquivos.urls')),
    path('api/', include('api.urls')),
    path('core/', include('core.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    