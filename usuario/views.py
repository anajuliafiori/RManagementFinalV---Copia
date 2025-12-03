# Imports do Django
from django.contrib.auth.decorators import login_required
from django.contrib.auth import logout # Removemos login e authenticate
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import check_password # Importamos de volta

# Imports do seu App
from .models import Usuario
# Não precisamos mais do CustomAuthForm, apenas do UsuarioForm
from .forms import UsuarioForm 

def auth_view(request):
    modo = request.GET.get('modo', 'login')
    form_cadastro = UsuarioForm()
    
    # Variáveis para o login manual
    login_error = None
    login_email_value = "" # Para preencher o email se o login falhar

    if request.method == 'POST':
        # --- CADASTRO ---
        # (Esta parte está correta e não muda)
        if request.GET.get('modo') == 'cadastro': 
            form_cadastro = UsuarioForm(request.POST)
            if form_cadastro.is_valid():
                form_cadastro.save()
                messages.success(request, 'Cadastro realizado com sucesso! Faça o login.')
                return redirect('/usuario/auth/?modo=login')
            else:
                # Não mostramos mais o 'messages.error' redundante
                modo = 'cadastro' 

        # --- LOGIN (Voltamos ao método manual) ---
        else:
            email = request.POST.get('email')
            senha = request.POST.get('senha')
            login_email_value = email # Salva o email para reenviar ao template
            
            try:
                usuario = Usuario.objects.get(email=email)
                
                # Verificamos a senha manualmente
                if check_password(senha, usuario.senha):
                    # SUCESSO: Logamos o usuário na sessão
                    request.session['usuario_id'] = usuario.id
                    request.session['usuario_nome'] = usuario.nome
                    messages.success(request, f'Bem-vindo, {usuario.nome}!')
                    return redirect('gestao:kanban_view')
                else:
                    # Senha incorreta
                    login_error = 'Usuário ou senha inválidos.'
                    modo = 'login'
                    
            except Usuario.DoesNotExist:
                # Usuário não encontrado
                login_error = 'Usuário ou senha inválidos.'
                modo = 'login'

    # Renderiza a página
    return render(request, 'usuario/auth.html', {
        'modo': modo,
        'form_cadastro': form_cadastro,
        'login_error': login_error,           # Passa o erro de login
        'login_email_value': login_email_value  # Passa o email digitado
    })


def logout_view(request):
    # Seu logout já estava correto para limpar a sessão manualmente
    try:
        del request.session['usuario_id']
        del request.session['usuario_nome']
    except KeyError:
        pass 

    # O logout() do Django limpa o resto da sessão
    logout(request)
    messages.success(request, 'Você saiu da sua conta.')
    return redirect('/') 


def listar_usuario(request):
    integrantes = Usuario.objects.filter(funcao='Membro').order_by("nome")
    mentores = Usuario.objects.filter(funcao='Mentor').order_by("nome")
    coordenadores = Usuario.objects.filter(funcao='Coordenador').order_by("nome")

    context = {
        "integrantes": integrantes,
        "mentores": mentores,
        "coordenadores": coordenadores,
    }

    return render(request, "usuario/listar_membros.html", context)
