import requests
from requests.auth import HTTPBasicAuth
from datetime import datetime
from django.shortcuts import render
from .models import Evento, EventoAPICustom  # Importa os dois modelos

# --- Função Auxiliar de Formatação (Data do Card) ---
def formatar_data_card(data_inicio, data_fim):
    """Formata datas (objetos datetime) para o formato do card."""
    if not data_inicio or not data_fim:
        return ""
    meses = {1: "JAN", 2: "FEV", 3: "MAR", 4: "ABR", 5: "MAI", 6: "JUN", 7: "JUL", 8: "AGO", 9: "SET", 10: "OUT", 11: "NOV", 12: "DEZ"}
    try:
        mes_str = meses.get(data_inicio.month, "")
        if data_inicio.day == data_fim.day:
            return f"{data_inicio.day:02d}<br>{mes_str}"
        else:
            return f"{data_inicio.day:02d} - {data_fim.day:02d}<br>{mes_str}"
    except Exception as e:
        print(f"Erro ao formatar data do card: {e}")
        return ""

# --- View Principal ---
def listar_eventos_api(request):
    
    # --- 1. Definir Placeholders Padrão ---
    placeholder_img = "/static/images/placeholder_banner.jpg" 
    placeholder_desc = "Mais informações sobre este evento serão disponibilizadas em breve."
    placeholder_ingresso = "https://www.portaldaindustria.com.br/sesi/canais/torneio-de-robotica/"

    lista_final_eventos = []
    
    # ==================================================================
    # PARTE A: Buscar eventos da API da FIRST e "decorar"
    # ==================================================================
    try:
        # ======================================================
        # POR FAVOR, USE UMA NOVA CHAVE DE API AQUI
        # ======================================================
        FRC_API_USERNAME = 'anajuliafiori'
        FRC_API_KEY = '173fb407-a7e4-4995-a2da-74bf87e5ce33'
        
        # ======================================================
        # BUG 1 CORRIGIDO: Mudei a temporada para 2024
        # ======================================================
        season = 2025 # Temporada
        
        url = f"https://frc-api.firstinspires.org/v3.0/{season}/events"
        headers = {'Accept': 'application/json'}

        print(f"Buscando API da FIRST para a temporada {season}...") # Print de debug

        response = requests.get(url, headers=headers, auth=HTTPBasicAuth(FRC_API_USERNAME, FRC_API_KEY))
        response.raise_for_status()
        data = response.json()
        
        eventos_encontrados = data.get('Events', [])
        print(f"API retornou {len(eventos_encontrados)} eventos no total para {season}.") # Print de debug

        for evento_api in eventos_encontrados:
            if evento_api.get('country') == 'Brazil':
                
                event_code = evento_api.get('code')
                
                # ======================================================
                # BUG 2 CORRIGIDO: O 'print' foi movido para DENTRO do loop
                # ======================================================
                print(f"*** Evento do BRASIL encontrado: {event_code} - {evento_api.get('name')} ***")
                
                # Valores padrão
                custom_img = placeholder_img
                custom_desc_curta = "Regional organizado pelo SESI para classificação de equipes brasileiras para o FIRST Championship"
                custom_desc_longa = "Venha fazer parte da melhor experiência de inovação no maior festival de robótica do Brasil!"
                custom_ingresso = placeholder_ingresso
                
                # Tenta buscar dados customizados no BD
                try:
                    custom_data = EventoAPICustom.objects.get(event_code=event_code)
                    if custom_data.imagem_banner:
                        custom_img = custom_data.imagem_banner.url
                    if custom_data.descricao_detalhada:
                        custom_desc_longa = custom_data.descricao_detalhada
                    if custom_data.ingresso_url:
                        custom_ingresso = custom_data.ingresso_url
                except EventoAPICustom.DoesNotExist:
                    pass # Usa os valores padrão

                # Converte datas string da API para objetos datetime
                data_inicio_obj = datetime.fromisoformat(evento_api.get('dateStart').replace("Z", "+00:00"))
                data_fim_obj = datetime.fromisoformat(evento_api.get('dateEnd').replace("Z", "+00:00"))

                lista_final_eventos.append({
                    'local': f"Presencial, {evento_api.get('city', 'N/A')} - {evento_api.get('stateprov', 'N/A')}",
                    'nome': evento_api.get('name'),
                    'descricao': custom_desc_curta,
                    'data_formatada': formatar_data_card(data_inicio_obj, data_fim_obj),
                    'dateStart_raw': data_inicio_obj.isoformat(),
                    'dateEnd_raw': data_fim_obj.isoformat(),
                    'descricao_detalhada': custom_desc_longa,
                    'imagem_url': custom_img,
                    'ingresso_url': custom_ingresso,
                    'icone_logo': 'first', # Logo da FIRST
                })

    except requests.exceptions.RequestException as e:
        print(f"Erro ao acessar a API da FIRST: {e}")
    except Exception as e:
        print(f"Erro ao processar eventos da API: {e}")


    # ==================================================================
    # PARTE B: Buscar eventos 100% manuais do seu modelo 'Evento'
    # ==================================================================
    try:
        eventos_manuais = Evento.objects.all()
        if eventos_manuais:
            print(f"--- Encontrados {eventos_manuais.count()} eventos manuais no BD ---") # Print de debug

        for ev in eventos_manuais:
            img_url = ev.imagem_banner.url if ev.imagem_banner else placeholder_img
            
            lista_final_eventos.append({
                'local': f"Presencial, {ev.cidade} - {ev.estado}",
                'nome': ev.titulo,
                'descricao': ev.descricao_curta,
                'data_formatada': formatar_data_card(ev.data_inicio, ev.data_fim),
                'dateStart_raw': ev.data_inicio.isoformat(),
                'dateEnd_raw': ev.data_fim.isoformat(),
                'descricao_detalhada': ev.descricao,
                'imagem_url': img_url,
                'ingresso_url': ev.ingresso_url or placeholder_ingresso,
                'icone_logo': ev.icone_logo, # ex: 'obr'
            })
    except Exception as e:
        print(f"Erro ao processar eventos manuais: {e}")

    # ==================================================================
    # PARTE C: Ordenar a lista final por data de início
    # ==================================================================
    lista_final_eventos_ordenada = sorted(lista_final_eventos, key=lambda e: e['dateStart_raw'])

    context = {
        'eventos': lista_final_eventos_ordenada
    }

    # O print foi removido daqui

    return render(request, 'api/eventos.html', context)