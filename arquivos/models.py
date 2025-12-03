from django.db import models
from django.contrib.auth.models import User

class Pasta(models.Model):
    nome = models.CharField(max_length=255, unique=True)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome

class Arquivo(models.Model):
    pasta = models.ForeignKey(Pasta, on_delete=models.CASCADE, null=True, blank=True)
    nome = models.CharField(max_length=255)
    arquivo = models.FileField(upload_to='arquivos/')
    criado_em = models.DateTimeField(auto_now_add=True)
    categoria = models.ForeignKey('Categoria', on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.nome 

class Categoria(models.Model):
    nome = models.CharField(max_length=255)

    def __str__(self):
        return self.nome



class Lancamento(models.Model):
    """ Modelo para o lançamento financeiro. Equivalente ao seu 'Arquivo'. """
    descricao = models.CharField(max_length=255)                  # Era 'nome'
    valor = models.FileField(upload_to='financeiro/')  # Era 'arquivo' (FileField)
    categoria = models.CharField(max_length=255)                  # Era 'pasta', continua como CharField
    data_lancamento = models.DateTimeField(auto_now_add=True)     # Era 'criado_em'

    def __str__(self):
        return self.descricao

# Models da Galeria
class CategoriaG(models.Model):
    nome = models.CharField(max_length=100, unique=True)
    capa = models.ImageField(upload_to="galeria/capas/", blank=True, null=True)
    criado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)

    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome


class Foto(models.Model):
    categoria = models.ForeignKey(CategoriaG, on_delete=models.CASCADE, related_name="fotos")
    imagem = models.ImageField(upload_to="galeria/fotos/")
    enviado_por = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    enviado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.categoria.nome} - {self.id}"