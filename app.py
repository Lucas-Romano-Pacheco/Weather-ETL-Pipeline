import streamlit as st
import requests
import pandas as pd
from datetime import datetime
import os

# --- CONFIGURAÇÃO ---
st.set_page_config(page_title="Weather Data Pipeline", page_icon="🌤️", layout="wide")
API_KEY = "0853b530954399ac6a7de3896d95fe82"  # Lembre-se de trocar ou usar st.secrets
HISTORY_FILE = "history.csv"

# --- FUNÇÕES ---
def get_weather(city):
    """Consulta a API e retorna JSON"""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric&lang=pt_br"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return None

def save_to_history(city, temp, humidity, condition):
    """Salva a consulta num arquivo CSV (Simulando um Banco de Dados)"""
    new_data = {
        "Data_Consulta": [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
        "Cidade": [city],
        "Temperatura": [temp],
        "Umidade": [humidity],
        "Condicao": [condition]
    }
    df_new = pd.DataFrame(new_data)
    
    if os.path.exists(HISTORY_FILE):
        df_new.to_csv(HISTORY_FILE, mode='a', header=False, index=False)
    else:
        df_new.to_csv(HISTORY_FILE, mode='w', header=True, index=False)

def load_history():
    """Lê o histórico para exibir"""
    if os.path.exists(HISTORY_FILE):
        return pd.read_csv(HISTORY_FILE)
    return pd.DataFrame()

# --- FRONTEND ---
st.title("🌤️ Weather ETL Pipeline")
st.markdown("Dashboard de monitoramento climático com **persistência de dados**.")

# Layout em abas (Deixa muito mais profissional)
tab1, tab2 = st.tabs(["🔍 Consulta em Tempo Real", "📊 Histórico de Dados"])

with tab1:
    city = st.text_input("Digite a cidade:", placeholder="Ex: Curitiba")
    
    if st.button("Executar Pipeline"):
        if not city:
            st.warning("Insira uma cidade.")
        else:
            with st.spinner("Extraindo dados da API..."):
                data = get_weather(city)
            
            if data:
                # Extração de variáveis
                temp = data['main']['temp']
                hum = data['main']['humidity']
                desc = data['weather'][0]['description']
                
                # Exibição (KPIs)
                col1, col2, col3 = st.columns(3)
                col1.metric("Temperatura", f"{temp}°C")
                col2.metric("Umidade", f"{hum}%")
                col3.metric("Condição", desc.title())
                
                # Passo de Carga (Load)
                save_to_history(city, temp, hum, desc)
                st.success(f"Dados de {city} extraídos e salvos no Histórico com sucesso!")
            else:
                st.error("Erro ao coletar dados. Verifique a cidade ou API Key.")

with tab2:
    st.header("Histórico de Consultas (Data Lake Simulado)")
    df = load_history()
    
    if not df.empty:
        # Mostra a tabela e permite ordenar
        st.dataframe(df.sort_values(by="Data_Consulta", ascending=False), use_container_width=True)
        
        # Botão de download (Muito útil para negócios)
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Baixar Dados (CSV)",
            data=csv,
            file_name="dados_climaticos.csv",
            mime="text/csv",
        )
    else:
        st.info("Nenhuma consulta realizada ainda.")