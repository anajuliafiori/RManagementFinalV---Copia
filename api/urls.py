from django.urls import path
from . import views
app_name = 'api'

urlpatterns = [
    path('eventos/', views.listar_eventos_api, name='lista_eventos'),
]
