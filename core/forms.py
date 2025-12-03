from django import forms
from .models import TimelineEvent

class TimelineEventForm(forms.ModelForm):
    class Meta:
        model = TimelineEvent
        # REMOVA 'position' desta lista
        fields = ['title', 'description', 'year', 'dot_color'] 
        
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Título do Acontecimento'}),
            'description': forms.Textarea(attrs={'placeholder': 'Descreva o que aconteceu...', 'rows': 4}),
            'year': forms.NumberInput(attrs={'placeholder': 'Ano (ex: 2024)'}),
            'dot_color': forms.Select(), 
            # O widget 'position' foi REMOVIDO
        }