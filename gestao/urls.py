from django.urls import path
from . import views
from .views import RoboCreateView, RoboListView
from .views import FeedbackCreateView, FeedbackListView


app_name = 'gestao'  # adiciona o namespace para o app

urlpatterns = [
    path("", views.kanban_view, name="kanban_view"),
    path('criar_tarefa/', views.criar_tarefa, name='criar_tarefa'),
    path("listar/", views.listar_pecas, name="listar_pecas"),
    path("cadastrarPecas/", views.cadastrarPecas, name="cadastrarPecas"),
    path('robos/', RoboListView.as_view(), name='robo_list'),
    path('robos/novo/', RoboCreateView.as_view(), name='robo_form'),
    path('atualizar_tarefa/<int:tarefa_id>/', views.atualizar_tarefa, name='atualizar_tarefa'),
    path('editar_tarefa/<int:tarefa_id>/', views.editar_tarefa, name='editar_tarefa'),
    path("excluir_tarefa/<int:tarefa_id>/", views.excluir_tarefa, name="excluir_tarefa"),
    path('listar_feedbacks/', FeedbackListView.as_view(), name='lista_feedbacks'),
    path('cadastrar/', FeedbackCreateView.as_view(), name='cadastrar_feedbacks'),
    path('pecas/editar/<int:peca_id>/', views.editar_peca, name='editar_peca'),
    path('pecas/excluir/<int:peca_id>/', views.excluir_peca, name='excluir_peca'),
    path('robo/excluir/<int:robo_id>/', views.excluir_robo, name='excluir_robo'),
    

    # 🆕 Novas URLs para Edição e Exclusão
]