# core/admin.py
from django.contrib import admin
from .models import TimelineEvent

# Use @admin.register para uma sintaxe mais limpa
@admin.register(TimelineEvent)
class TimelineEventAdmin(admin.ModelAdmin):
    
    # <<< REMOVIDO 'position_vertical' DAQUI >>>
    list_display = ('title', 'year', 'dot_color') 
    
    # <<< REMOVIDO 'position_vertical' DAQUI >>>
    list_filter = ('year', 'dot_color') 
    
    search_fields = ('title', 'description')

# Você não precisa da linha admin.site.register(TimelineEvent, TimelineEventAdmin) se usar o @admin.register