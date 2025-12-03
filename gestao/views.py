from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Tarefa, Pecas
from .forms import PecasForm, RoboForm
from django.views.generic.edit import CreateView
from django.views.generic import ListView
from django.urls import reverse_lazy
from .models import Robo
from django.views.generic import ListView
from .models import Feedbacks
from .forms import FeedbacksForm
from usuario.models import Usuario
from django.http import JsonResponse
import json
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from .models import Feedbacks
from django.http import JsonResponse
from .forms import PecasForm
from django.http import HttpResponseForbidden

def kanban_view(request):
    tarefas_afazer = Tarefa.objects.filter(status='a_fazer')
    tarefas_fazendo = Tarefa.objects.filter(status='fazendo')
    tarefas_pronto = Tarefa.objects.filter(status='pronto')

    usuarios = Usuario.objects.all()

    return render(request, 'gestao/tarefas.html', {
        'tarefas_afazer': tarefas_afazer,
        'tarefas_fazendo': tarefas_fazendo,
        'tarefas_pronto': tarefas_pronto,
        'usuarios': usuarios,
    })

def criar_tarefa(request):
    if request.method == 'POST':
        descricao = request.POST.get('nome')
        data = request.POST.get('data')
        membro_id = request.POST.get('membro_responsavel')

        if descricao and membro_id:
            membro = Usuario.objects.get(id=membro_id)
            Tarefa.objects.create(
                descricao=descricao,
                data=data,
                membro_responsavel=membro,
                status='a_fazer'  # ou outro padrão se quiser
            )
        return redirect('gestao:kanban_view')

    return redirect('gestao:kanban_view')

def atualizar_tarefa(request, tarefa_id):
    if request.method == 'POST':
        data = json.loads(request.body)
        novo_status = data.get('status')

        try:
            tarefa = Tarefa.objects.get(id=tarefa_id)
            tarefa.status = novo_status
            tarefa.save()
            return JsonResponse({'success': True})
        except Tarefa.DoesNotExist:
            return JsonResponse({'success': False, 'error': 'Tarefa não encontrada'}, status=404)

    return JsonResponse({'success': False, 'error': 'Método não permitido'}, status=405)

def editar_tarefa(request, tarefa_id):
    tarefa = get_object_or_404(Tarefa, id=tarefa_id)

    if request.method == 'POST':
        tarefa.descricao = request.POST.get('nome')
        tarefa.data = request.POST.get('data')
        tarefa.membro_responsavel_id = request.POST.get('membro_responsavel')
        tarefa.save()
        return redirect('gestao:kanban_view')

    return redirect('gestao:kanban_view')

@csrf_exempt
def excluir_tarefa(request, tarefa_id):
    if request.method == "POST":
        try:
            tarefa = Tarefa.objects.get(id=tarefa_id)
            tarefa.delete()
            return JsonResponse({"success": True})
        except Tarefa.DoesNotExist:
            return JsonResponse({"success": False, "error": "Tarefa não encontrada"})
    return JsonResponse({"success": False, "error": "Método inválido"})


# Cadastro de robô
class RoboCreateView(CreateView):
    model = Robo
    # O template_name não é mais usado para o POST, 
    # mas poderia ser usado se alguém acessasse a URL /novo/ diretamente
    template_name = 'gestao/robo_form.html' 
    fields = ['nome', 'temporada', 'imagem', 'pecas', 'descricao']
    success_url = reverse_lazy('gestao:robo_list')

    def form_valid(self, form):
        """
        Chamado se o formulário for VÁLIDO.
        """
        # Salva o objeto no banco de dados
        self.object = form.save()
        
        # Verifica se é uma requisição AJAX (feita pelo seu JavaScript)
        if self.request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            # Se for, retorna um JSON de sucesso
            return JsonResponse({'success': True})
        
        # Se não for AJAX, faz o comportamento padrão (redirecionar para success_url)
        return super().form_valid(form)

    def form_invalid(self, form):
        """
        Chamado se o formulário for INVÁLIDO.
        """
        
        # Verifica se é uma requisição AJAX
        if self.request.headers.get('X-Requested-With') == 'XMLHttpRequest':
            # Se for, retorna um JSON com os erros de validação
            # form.errors.get_json_data() é perfeito para o JavaScript
            return JsonResponse({'errors': form.errors.get_json_data()}, status=400)

        # Se não for AJAX, faz o comportamento padrão (que causa o seu erro!)
        # Por isso, é importante que o JavaScript esteja funcionando.
        return super().form_invalid(form)

# Listar robôs
class RoboListView(ListView):
    model = Robo
    template_name = 'gestao/robo_list.html'
    context_object_name = 'robos'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = RoboForm()
        context['pecas'] = Pecas.objects.all()  
        return context

def excluir_robo(request, robo_id):
    try:
        robo = Robo.objects.get(id=robo_id)
        robo_nome = robo.nome
        robo.delete()
        return JsonResponse({
            'status': 'success', 
            'message': f'Robô "{robo_nome}" excluído com sucesso.'
        })
    except Robo.DoesNotExist:
        return JsonResponse({
            'status': 'error', 
            'message': 'Robô não encontrado.'
        }, status=404)
    except Exception as e:
        return JsonResponse({
            'status': 'error', 
            'message': f'Erro ao excluir robô: {str(e)}'
        }, status=500)
        
# Listar peças
def listar_pecas(request):
    pecas = Pecas.objects.order_by("nome")
    return render(request, 'gestao/robo_list.html', {"pecas": pecas})

def cadastrarPecas(request):
    if request.method == 'POST':
        form = PecasForm(request.POST, request.FILES)
        
        if form.is_valid():
            form.save()
            
            # SUCESSO: Retorne um JSON de sucesso
            return JsonResponse({
                'status': 'success',
                'message': 'Peça cadastrada com sucesso!'
            }, status=201) # 201 = "Created" (Criado)
        
        else:
            # ERRO DE VALIDAÇÃO: Retorne os erros do formulário
            return JsonResponse({
                'status': 'error',
                'message': 'Houve um erro de validação.',
                'errors': form.errors # Isso envia os erros (ex: "Nome é obrigatório")
            }, status=400) # 400 = "Bad Request" (Requisição Inválida)
    
    # Se alguém tentar acessar a URL via GET, retorne um erro
    return JsonResponse({
        'status': 'error',
        'message': 'Método GET não permitido.'
    }, status=405) # 405 = "Method Not Allowed" (Método Não Permitido)

def editar_peca(request, peca_id):
    
    # Busca a peça que queremos editar
    peca_instancia = get_object_or_404(Pecas, id=peca_id)
    
    # Preenche o formulário 'PecasForm' com os dados recebidos (request.POST)
    # e com a imagem (request.FILES), informando que é para editar
    # a peça existente ('instance=peca_instancia')
    form = PecasForm(request.POST, request.FILES, instance=peca_instancia)
    
    # Verifica se os dados são válidos (ex: se o 'nome' não está em branco)
    if form.is_valid():
        try:
            # Salva a peça no banco de dados
            peca_salva = form.save()
            
            # Prepara a resposta de sucesso para o JavaScript
            peca_data = {
                'id': peca_salva.id,
                'nome': peca_salva.nome,
                'codigo': peca_salva.codigo,
                'descricao': peca_salva.descricao,
                'imagem_url': None
            }
            # Adiciona a URL da imagem se ela existir
            if peca_salva.imagem:
                peca_data['imagem_url'] = peca_salva.imagem.url

            return JsonResponse({'status': 'success', 'peca': peca_data})
        
        except Exception as e:
            # Se der erro ao salvar
            return JsonResponse({'status': 'error', 'message': f'Erro ao salvar no banco: {str(e)}'}, status=400)
    else:
        # Se os dados não forem válidos (ex: nome em branco), retorna os erros
        return JsonResponse({'status': 'error', 'message': 'Dados inválidos.', 'errors': form.errors}, status=400)


# --- [NOVO] ADICIONE ESTA FUNÇÃO PARA EXCLUIR ---
def excluir_peca(request, peca_id):
    peca = get_object_or_404(Pecas, id=peca_id)
    
    try:
        peca.delete() # Exclui a peça do banco de dados
        
        # Retorna uma resposta de sucesso para o JavaScript
        return JsonResponse({'status': 'success'})
    except Exception as e:
        # Em caso de erro, retorna uma mensagem de erro
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)

# VIEW 1: Cadastrar Novo Feedback (com suporte a AJAX)
class FeedbackCreateView(CreateView):
    model = Feedbacks
    form_class = FeedbacksForm 
    template_name = 'gestao/lista_feedbacks.html' 
    success_url = reverse_lazy('gestao:lista_feedbacks')

    def form_valid(self, form):
        self.object = form.save(commit=False)
        self.object.save()
        form.save_m2m()
        self.object.refresh_from_db()
        if self.request.headers.get('x-requested-with') == 'XMLHttpRequest':
            membro_obj = self.object.membros.all().first()
            nome_membro = membro_obj.nome if membro_obj else 'NOME NÃO ENCONTRADO'
            return JsonResponse({
                'success': True,
                'id': self.object.id,
                'mes': self.object.get_mes_display(),
                'media': str(self.object.media),
                'nome_membro': nome_membro,
                'entregou_atividades': self.object.entregou_atividades,
                'foi_treinos': self.object.foi_treinos,
                'participou_oficinas': self.object.participou_oficinas,
                'obs': self.object.obs or "",
            })
        return super().form_valid(form)

class FeedbackListView(ListView):
    model = Feedbacks
    context_object_name = 'feedbacks'
    template_name = 'gestao/lista_feedbacks.html'

    def get_queryset(self):
        return Feedbacks.objects.all().prefetch_related('membros').order_by('-data_registro')

    # 👉 Adiciona o formulário ao contexto (pra usar no modal)
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = FeedbacksForm()
        context['membros'] = Usuario.objects.all()
        return context