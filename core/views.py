# core/views.py
from django.shortcuts import render, redirect, get_object_or_404 # Importa o get_object_or_404
from .models import TimelineEvent
from .forms import TimelineEventForm
from django.db.models import Min, Max 
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST
from .models import TimelineEvent
from .forms import TimelineEventForm


def timeline_page_view(request):
    """
    Renderiza a página principal da timeline.
    - GET: Lista todos os eventos e mostra um formulário de adição vazio.
    - POST: Processa o formulário de adição de um novo evento.
    """
    
    # Lógica para "Adicionar" (POST vem do modal 'eventModal')
    if request.method == 'POST':
        form = TimelineEventForm(request.POST)
        if form.is_valid():
            form.save()
            # Redireciona para a mesma página para ver o novo evento
            return redirect('core:timeline') 
        # Se o formulário for inválido, ele será renderizado com erros
        # (o 'context' abaixo vai pegar esse 'form' com erros)
    
    # Lógica para "Listar" (GET)
    else:
        # Cria um formulário limpo para o modal de "Adicionar"
        form = TimelineEventForm() 

    # Pega todos os eventos do banco, ordenados pelo 'year' (definido no Model)
    events = TimelineEvent.objects.all() 
    
    context = {
        'events': events,
        'form': form, # Passa o formulário para os 3 modais usarem
    }
    
    # Renderiza o seu template
    return render(request, 'core/timeline.html', context)


@require_POST # Garante que esta view só aceita POST
def edit_event(request, pk):
    """
    Processa a edição de um evento existente (vem do modal 'editModal').
    """
    event = get_object_or_404(TimelineEvent, pk=pk)
    
    # Preenche o formulário com os dados do POST e a instância do evento
    form = TimelineEventForm(request.POST, instance=event)
    
    if form.is_valid():
        form.save()
        
    # Redireciona de volta para a página da timeline
    return redirect('core:timeline')


@require_POST # Garante que esta view só aceita POST
def delete_event(request, pk):
    """
    Processa a exclusão de um evento (vem do modal 'deleteModal').
    """
    event = get_object_or_404(TimelineEvent, pk=pk)
    event.delete()
    return redirect('core:timeline')


# =======================================================
# NOVA VIEW DE EDIÇÃO
# =======================================================
def timeline_edit_view(request, pk):
    # Pega o evento específico pelo ID (pk) ou retorna um erro 404
    event = get_object_or_404(TimelineEvent, pk=pk)
    
    if request.method == 'POST':
        # Carrega o formulário com os dados enviados E com o evento existente
        form = TimelineEventForm(request.POST, instance=event)
        if form.is_valid():
            form.save()
            return redirect('core:timeline') # Volta para a timeline
    else:
        # Se for GET, apenas carrega o formulário com os dados do evento
        form = TimelineEventForm(instance=event)
    
    context = {
        'form': form,
        'event': event # Passa o evento para o template (para o título, etc.)
    }
    return render(request, 'core/timeline_edit.html', context)


# =======================================================
# NOVA VIEW DE EXCLUSÃO
# =======================================================
def timeline_delete_view(request, pk):
    event = get_object_or_404(TimelineEvent, pk=pk)
    
    if request.method == 'POST':
        # Se o formulário de confirmação for enviado, exclui o evento
        event.delete()
        return redirect('core:timeline') # Volta para a timeline
    
    # Se for GET, apenas mostra a página de confirmação
    context = {
        'event': event
    }
    return render(request, 'core/timeline_delete_confirm.html', context)