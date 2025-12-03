from django.contrib import admin
from .models import Robo, Pecas, Feedbacks # Importa seus modelos

# Registra o modelo Robo para que ele apareça na área de administração
admin.site.register(Robo)

# Registra o modelo Pecas para que ele também apareça

admin.site.register(Feedbacks)