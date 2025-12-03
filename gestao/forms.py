from django import forms
from .models import Pecas, Robo, Tarefa, Feedbacks, Usuario

class PecasForm(forms.ModelForm):
    class Meta:
        model = Pecas
        fields = ['nome', 'codigo', 'descricao', 'imagem']

class RoboForm(forms.ModelForm):
    class Meta:
        model = Robo
        fields = ['nome', 'temporada', 'pecas', 'descricao', 'imagem']

class TarefaForm(forms.ModelForm):
    class Meta:
        model = Tarefa
        fields = ['descricao', 'prioridade', 'status', 'membro_responsavel', 'data']
        widgets = {
            'descricao': forms.TextInput(attrs={'class': 'form-control'}),
            'prioridade': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'membro_responsavel': forms.Select(attrs={'class': 'form-control'}),
            'data': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }

class FeedbacksForm(forms.ModelForm):
    class Meta:
        model = Feedbacks
        fields = ['membros','mes', 'entregou_atividades', 'foi_treinos', 'participou_oficinas', 'obs', 'media']