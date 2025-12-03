from django.shortcuts import redirect
from functools import wraps

def mentor_ou_financeiro_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        usuario = request.user.usuario  # acesso ao seu modelo Usuario

        # Mentor pode tudo
        if usuario.funcao == "Mentor":
            return view_func(request, *args, **kwargs)

        # Membro de Negócios = financeiro
        if usuario.funcao == "Membro" and usuario.cargo == "Negócios":
            return view_func(request, *args, **kwargs)

        # Sem permissão
        return redirect("arquivos:financeiro")

    return wrapper