from django.contrib import admin
from .models import Evento, EventoAPICustom # Importa ambos

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'data_inicio', 'cidade')
    list_filter = ('cidade', 'estado', 'data_inicio')
    search_fields = ('titulo', 'local')

@admin.register(EventoAPICustom)
class EventoAPICustomAdmin(admin.ModelAdmin):
    list_display = ('event_code', 'ingresso_url')
    search_fields = ('event_code',)