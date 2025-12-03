from .models import Usuario 

def informacoes_usuario_logado(request):
    """
    Busca o usuário completo a partir do 'usuario_id' salvo na sessão
    e o torna disponível em todos os templates como a variável 'usuario_logado'.
    """
    try:
        user_id = request.session.get('usuario_id')
        
        if user_id:
            # <<< MUDANÇA IMPORTANTE AQUI >>>
            # Agora busca no modelo correto: 'Usuario'
            usuario = Usuario.objects.get(id=user_id)
            return {'usuario_logado': usuario}
            
    except Usuario.DoesNotExist:
        return {}
        
    return {}