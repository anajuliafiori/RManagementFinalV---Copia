from django.urls import path
from . import views

app_name = 'usuario'

urlpatterns = [
    path('auth/', views.auth_view, name='auth'),
    path('logout/', views.logout_view, name='logout'),
    path('listar/', views.listar_usuario, name='listar'),
]

