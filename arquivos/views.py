from django.shortcuts import render, redirect, get_object_or_404
from .models import Arquivo, Categoria, Lancamento, CategoriaG, Foto, Pasta
from .forms import CategoriaFormG, FotoFormG
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.db import IntegrityError


# ======================================
#  GALERIA (Categorias e Fotos)
# ======================================

def galeria_categorias(request):
    categorias = CategoriaG.objects.all().order_by("-criado_em")
    form = CategoriaFormG()  # modal precisa disso

    return render(request, "arquivos/categorias.html", {
        "categorias": categorias,
        "form": form
    })


def criar_categoria_galeria(request):
    if request.method == "POST":
        form = CategoriaFormG(request.POST, request.FILES)
        if form.is_valid():
            categoria = form.save(commit=False)
            if request.user.is_authenticated:
                categoria.criado_por = request.user
            categoria.save()
            return redirect("arquivos:galeria_categorias")

        categorias = CategoriaG.objects.all().order_by("-criado_em")
        return render(request, "arquivos/categorias.html", {
            "categorias": categorias,
            "form": form
        })

    return redirect("arquivos:galeria_categorias")


def galeria_fotos(request, categoria_id):
    categoria = get_object_or_404(CategoriaG, id=categoria_id)

    if request.method == "POST":
        form = FotoFormG(request.POST, request.FILES)
        if form.is_valid():
            foto = form.save(commit=False)
            foto.categoria = categoria
            foto.save()
            return redirect("arquivos:galeria_fotos", categoria_id=categoria_id)
    else:
        form = FotoFormG()

    fotos = categoria.fotos.all()

    return render(request, "arquivos/fotos.html", {
        "categoria": categoria,
        "fotos": fotos,
        "form": form
    })


def deletar_categoria(request, categoria_id):
    categoria = get_object_or_404(CategoriaG, pk=categoria_id)
    if request.method == "POST":
        categoria.delete()
    return redirect("arquivos:galeria_categorias")


def excluir_foto_view(request, foto_id):
    foto = get_object_or_404(Foto, id=foto_id)
    categoria_id = foto.categoria.id
    if request.method == "POST":
        foto.imagem.delete(save=False)
        foto.delete()
    return redirect("arquivos:galeria_fotos", categoria_id=categoria_id)



# ======================================
#  ARQUIVOS (Pastas e Arquivos)
# ======================================

def arquivos_view(request):
    pastas = Pasta.objects.all().order_by("nome")
    return render(request, "arquivos/arquivos.html", {"pastas_db": pastas})


def criar_pasta(request):
    if request.method == "POST":
        nome = request.POST.get("nome")

        if Pasta.objects.filter(nome=nome).exists():
            messages.error(request, "Já existe uma pasta com esse nome.")
            return redirect("/arquivos:arquivos")

        Pasta.objects.create(nome=nome)
        messages.success(request, "Pasta criada com sucesso!")
        return redirect("arquivos:arquivos")

    return redirect("arquivos:arquivos")


def ver_pasta(request, id):
    pasta = get_object_or_404(Pasta, id=id)
    arquivos = Arquivo.objects.filter(pasta=pasta)
    return render(request, "arquivos/ver_pasta.html", {
        "pasta": pasta,
        "arquivos": arquivos
    })


def upload_arquivo(request, pasta_id):
    pasta = get_object_or_404(Pasta, id=pasta_id)

    if request.method == "POST":
        nome = request.POST.get("nome")
        arquivo = request.FILES.get("arquivo")

        if not nome or not arquivo:
            messages.error(request, "Preencha todos os campos.")
            return redirect("arquivos:ver_pasta", id=pasta_id)

        Arquivo.objects.create(nome=nome, arquivo=arquivo, pasta=pasta)
        messages.success(request, "Arquivo enviado com sucesso.")
        return redirect("arquivos:ver_pasta", id=pasta_id)

    return redirect("arquivos:ver_pasta", id=pasta_id)


@require_POST
def editar_pasta(request, pk):
    try:
        pasta = get_object_or_404(Pasta, pk=pk)
        novo_nome = request.POST.get("nome")

        if not novo_nome:
            return JsonResponse({'status': 'error', 'message': 'Nome não pode ser vazio.'}, status=400)

        if pasta.nome == novo_nome:
            return JsonResponse({'status': 'success', 'novo_nome': novo_nome})

        pasta.nome = novo_nome
        pasta.save()

        return JsonResponse({'status': 'success', 'novo_nome': novo_nome})

    except IntegrityError:
        return JsonResponse({'status': 'error', 'message': f'O nome "{novo_nome}" já existe.'}, status=400)
    except Exception as e:
        return JsonResponse({'status': 'error', 'message': f'Erro interno: {str(e)}'}, status=500)


def excluir_pasta(request, id):
    pasta = get_object_or_404(Pasta, id=id)
    pasta.delete()
    return redirect("/arquivos/")


def editar_arquivo(request, id):
    arquivo = get_object_or_404(Arquivo, id=id)

    if request.method == "POST":
        arquivo.nome = request.POST.get("nome")
        if "arquivo" in request.FILES:
            arquivo.arquivo = request.FILES["arquivo"]
        arquivo.save()

        if arquivo.pasta:
            return redirect("arquivos:ver_pasta", id=arquivo.pasta.id)
        else:
            return redirect("arquivos:ver_categoria_arquivos", categoria_id=arquivo.categoria.id)



def excluir_arquivo(request, arquivo_id):
    arquivo = get_object_or_404(Arquivo, id=arquivo_id)

    if arquivo.pasta:
        destino = redirect("arquivos:ver_pasta", id=arquivo.pasta.id)
    else:
        destino = redirect("arquivos:ver_categoria_arquivos", categoria_id=arquivo.categoria.id)

    arquivo.delete()
    return destino



# ======================================
#  FINANCEIRO (Categorias + Arquivos)
# ======================================

def financeiro_view(request):
    categorias = Categoria.objects.all().order_by("nome")
    return render(request, "arquivos/financeiro.html", {"categorias": categorias})


def criar_categoria_financeiro(request):
    if request.method == "POST":
        nome = request.POST.get("nome")
        if nome:
            Categoria.objects.create(nome=nome)
        return redirect("arquivos:financeiro")
    return redirect("arquivos:financeiro")


def ver_categoria(request, categoria_id=None, categoria_nome=None):
    if categoria_id:
        categoria = get_object_or_404(Categoria, id=categoria_id)
    elif categoria_nome:
        categoria = get_object_or_404(Categoria, nome=categoria_nome)
    else:
        return redirect("arquivos:financeiro")

    arquivos = Arquivo.objects.filter(categoria=categoria)

    return render(request, "arquivos/ver_categoria.html", {
        "categoria": categoria,
        "arquivos": arquivos
    })


def editar_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)

    if request.method == "POST":
        novo_nome = request.POST.get("nome")
        if novo_nome:
            antigo = categoria.nome
            categoria.nome = novo_nome
            categoria.save()
            Lancamento.objects.filter(categoria=antigo).update(categoria=novo_nome)

        return redirect("arquivos:financeiro")

    return redirect("arquivos:financeiro")


def excluir_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    if request.method == "POST":
        categoria.delete()
    return redirect("arquivos:financeiro")


def ver_categoria_arquivos(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)
    arquivos = Arquivo.objects.filter(categoria=categoria)

    return render(request, "arquivos/ver_categoria.html", {
        "categoria": categoria,
        "arquivos": arquivos
    })


def upload_arquivo_categoria(request, categoria_id):
    categoria = get_object_or_404(Categoria, id=categoria_id)

    if request.method == "POST":
        nome = request.POST.get("nome_personalizado")
        arquivo = request.FILES.get("arquivo")

        Arquivo.objects.create(
            nome=nome,
            arquivo=arquivo,
            categoria=categoria
        )

        return redirect("arquivos:ver_categoria", categoria_id=categoria.id)

    return redirect("arquivos:ver_categoria", categoria_id=categoria.id)
