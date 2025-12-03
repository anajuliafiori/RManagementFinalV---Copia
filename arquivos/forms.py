from django import forms
from .models import CategoriaG, Foto, Arquivo

class CategoriaFormG(forms.ModelForm):
    class Meta:
        model = CategoriaG
        fields = ["nome", "capa"]

class FotoFormG(forms.ModelForm):
    class Meta:
        model = Foto
        fields = ["imagem"]

class ArquivoForm(forms.ModelForm):
    class Meta:
        model = Arquivo
        # Estes são os campos que aparecerão no formulário de upload
        fields = ['nome', 'arquivo']