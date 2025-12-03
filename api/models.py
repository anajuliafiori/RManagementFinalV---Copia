from django.db import models

# ======================================================================
# Modelo 'Evento' (para eventos 100% manuais, como OBR)
# (Baseado no seu, mas com campos adicionados para o modal)
# ======================================================================
class Evento(models.Model):
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True, help_text="Descrição longa para o modal")
    descricao_curta = models.TextField(blank=True, help_text="Descrição curta para o card")
    local = models.CharField(max_length=100)
    cidade = models.CharField(max_length=100)
    estado = models.CharField(max_length=2)
    # Usar DateTimeField é melhor para ordenação e para o Google Calendar
    data_inicio = models.DateTimeField()
    data_fim = models.DateTimeField()
    
    # --- Campos novos para o Modal ---
    imagem_banner = models.ImageField(upload_to='event_banners/', blank=True, null=True, help_text="Banner que aparecerá no modal")
    ingresso_url = models.URLField(max_length=500, blank=True, help_text="Link para a página de ingressos")
    
    # (Seu campo 'icone' é ótimo para sabermos qual logo mostrar)
    # Mudei o nome para ser mais claro
    icone_logo = models.CharField(max_length=50, blank=True, help_text="Nome do logo (ex: 'first', 'obr')") 

    def __str__(self):
        return f"[Manual] {self.titulo}"

# ======================================================================
# NOSSO NOVO MODELO (para "decorar" eventos da API)
# ======================================================================
class EventoAPICustom(models.Model):
    # Vamos usar o código do evento da FIRST (ex: "BRBR") como a chave
    event_code = models.CharField(max_length=20, primary_key=True, help_text="Código do evento da API da FIRST (ex: BRBR, BRSP, etc.)")
    
    # Nossos campos customizados
    imagem_banner = models.ImageField(upload_to='event_banners/', blank=True, null=True, help_text="Banner que aparecerá no modal")
    descricao_detalhada = models.TextField(blank=True, help_text="Descrição longa que aparecerá no modal (se quiser sobrescrever a da API)")
    ingresso_url = models.URLField(max_length=500, blank=True, help_text="Link para a página de ingressos do evento")

    def __str__(self):
        return f"[API Custom] {self.event_code}"