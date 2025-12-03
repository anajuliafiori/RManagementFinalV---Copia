from django.db import models

#Cadastro de Usuarios( Mentor ou Mmebro)
class Usuario(models.Model):
    FUNCAO_CHOICES = [
        ('Membro', 'Membro'),
        ('Mentor', 'Mentor'),
        ('Coordenador', 'Coordenador'),
    ]

    CARGO_CHOICES = [
        ('Marketing', 'Marketing'),
        ('Designer', 'Designer'),
        ('Mídias', 'Mídias'),
        ('Projetos Sociais', 'Projetos Sociais'),
        ('Negócios', 'Negócios'),
        ('Projetos de Robô', 'Projetos de Robô'),
        ('Elétrica', 'Elétrica'),
        ('Mecânica', 'Mecânica'),
        ('Outro', 'Outro'),
    ]

    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    funcao = models.CharField(max_length=50, choices=FUNCAO_CHOICES)
    cargo = models.CharField(max_length=50, choices=CARGO_CHOICES)
    senha = models.CharField(max_length=100)


    def __str__(self):
        return self.nome
    

    # 🔑 NOVO MÉTODO DE VERIFICAÇÃO 🔑
    def is_mentor(self):
        return self.funcao == 'Mentor'
