# core/models.py
from django.db import models

class TimelineEvent(models.Model):
    COLOR_CHOICES = [
        ('purple', 'Roxo'),
        ('blue', 'Azul'),
        ('green', 'Verde'),
        ('orange', 'Laranja'),
        ('red', 'Vermelho'),
        ('white', 'Branco'),
    ]

    # O campo 'position' e 'POSITION_CHOICES' foram REMOVIDOS
    # ...

    title = models.CharField(max_length=100, verbose_name="Título do Evento")
    description = models.TextField(verbose_name="Descrição", blank=True, null=True)
    year = models.IntegerField(verbose_name="Ano", default=2024)

    dot_color = models.CharField(
        max_length=10,
        choices=COLOR_CHOICES,
        default='white',
        verbose_name="Cor do Ponto"
    )

    class Meta:
        verbose_name = "Evento da Timeline"
        verbose_name_plural = "Eventos da Timeline"
        ordering = ['year']

    def __str__(self):
        return self.title