from django.urls import path
from . import views

app_name = 'arquivos'  # adiciona o namespace para o app

urlpatterns = [
    # página galeria
    path("galeria/", views.galeria_categorias, name="galeria_categorias"),
    path("galeria/<int:categoria_id>/", views.galeria_fotos, name="galeria_fotos"),
    path('categorias/criar/', views.criar_categoria_galeria, name='criar_categoria_galeria'),
    path('categorias/deletar/<int:categoria_id>/', views.deletar_categoria, name='deletar_categoria'),
    path('foto/<int:foto_id>/excluir/', views.excluir_foto_view, name='excluir_foto'),

    # Página financeiro
    path('financeiro/', views.financeiro_view, name='financeiro'),
    path('criar_categoria/', views.criar_categoria_financeiro, name='criar_categoria_financeiro'),
    path('excluir_categoria/<int:categoria_id>/', views.excluir_categoria, name='excluir_categoria'),
    path('editar_categoria/<int:categoria_id>/', views.editar_categoria, name='editar_categoria'),
    path('categoria/<int:categoria_id>/', views.ver_categoria, name='ver_categoria'),
    path('ver_categoria/nome/<str:categoria_nome>/', views.ver_categoria, name='ver_categoria_nome'),

    # ==== ARQUIVOS POR CATEGORIA (Financeiro) ====
    path('categoria/<int:categoria_id>/arquivos/', views.ver_categoria_arquivos, name='ver_categoria_arquivos'),
    path('categoria/<int:categoria_id>/upload_arquivo', views.upload_arquivo_categoria, name='upload_arquivo_categoria'),

    # página arquivos,
    path('', views.arquivos_view, name='arquivos'),
    path('criar_pasta/', views.criar_pasta, name='criar_pasta'),
    path('ver_pasta/<int:id>/', views.ver_pasta, name='ver_pasta'),
    path('arquivos/editar_pasta/<int:pk>/', views.editar_pasta, name='editar_pasta'),
    path('excluir_pasta/<int:id>/', views.excluir_pasta, name='excluir_pasta'),

    path('pasta/<int:pasta_id>/upload/', views.upload_arquivo, name='upload_arquivo'),
    path('arquivo/editar/<int:id>/', views.editar_arquivo, name='editar_arquivo'),
    path('arquivo/excluir/<int:arquivo_id>/', views.excluir_arquivo, name='excluir_arquivo'),

]