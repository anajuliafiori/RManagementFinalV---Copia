from django.db import models
from django.utils import timezone
from usuario.models import Usuario

#Cadastro de Peças
class Pecas(models.Model):
    nome = models.CharField('Nome da Peça', max_length=100)
    codigo = models.CharField('Código', max_length=30, blank=True, unique=True)
    descricao = models.TextField('Descrição', max_length=100, blank=True)
    imagem = models.ImageField('Imagem', upload_to='pecas/', blank=True, null=True)
    data = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
    
class Robo(models.Model):
    nome = models.CharField('Nome do Robô', max_length=100, unique=True)
    temporada = models.CharField('Temporada', max_length=50)
    # LINHA ADICIONADA ABAIXO:
    imagem = models.ImageField('Imagem do Robô', upload_to='robos_imagens/', blank=True, null=True)
    pecas = models.ManyToManyField(Pecas)
    descricao = models.TextField('Descrição', blank=True)

    def __str__(self):
        return self.nome
    
class Tarefa(models.Model):
    PRIORIDADES = [
        ('baixa', 'Baixa'),
        ('media', 'Média'),
        ('alta', 'Alta'),
    ]

    STATUS = [
        ('a_fazer', 'A Fazer'),
        ('fazendo', 'Fazendo'),
        ('pronto', 'Pronto'),
    ]

    descricao = models.CharField(max_length=100)
    prioridade = models.CharField(max_length=10, choices=PRIORIDADES)
    status = models.CharField(max_length=10, choices=STATUS, default='a_fazer')
    data = models.DateField(null=True, blank=True)

    # 👉 Campo novo: membro responsável
    membro_responsavel = models.ForeignKey(
        Usuario, on_delete=models.CASCADE, related_name='tarefas_responsavel', null=True,
    blank=True)

    def __str__(self):
        return f"{self.descricao} ({self.membro_responsavel})"
    

class Feedbacks(models.Model):
    MESES_CHOICES = [
        ('01', 'Janeiro'), ('02', 'Fevereiro'), ('03', 'Março'),
        ('04', 'Abril'), ('05', 'Maio'), ('06', 'Junho'),
        ('07', 'Julho'), ('08', 'Agosto'), ('09', 'Setembro'),
        ('10', 'Outubro'), ('11', 'Novembro'), ('12', 'Dezembro'),
    ]

    MEDIA_CHOICES = [
        ('1', 'Muito ruim'),
        ('2', 'Ruim'),
        ('3', 'Regular ruim'),
        ('4', 'Regular'),
        ('5', 'Mediano'),
        ('6', 'Bom'),
        ('7', 'Muito bom'),
        ('8', 'Ótimo'),
        ('9', 'Excelente'),
        ('10', 'Perfeito')
    ]
    
    membros = models.ManyToManyField(Usuario)
    mes = models.CharField('Mês', max_length=20, choices=MESES_CHOICES)
    entregou_atividades = models.BooleanField('Entregou todas as atividades', default=False)
    foi_treinos = models.BooleanField('Foi em todos os treinos', default=False)
    participou_oficinas = models.BooleanField('Participou de oficinas', default=False)
    obs = models.TextField('Observações', blank=True, null=True)
    media = models.CharField('Média', max_length=2, choices=MEDIA_CHOICES)
    data_registro = models.DateTimeField(default=timezone.now) 

    def __str__(self):
        return f"Feedback do {self.mes}, sua média foi {self.media}."