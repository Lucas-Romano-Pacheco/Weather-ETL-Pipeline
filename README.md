# 🌤️ Weather ETL Pipeline

Este projeto é uma aplicação de **Engenharia de Dados** que consome dados de uma API externa em tempo real, exibe métricas climáticas e realiza a persistência desses dados em um histórico local (CSV) para análise futura.

## 🛠️ Arquitetura do Projeto

1.  **Ingestão:** Consumo da API pública *OpenWeatherMap* via Python (`requests`).
2.  **Processamento:** Tratamento do JSON bruto para extração de KPIs (Temperatura, Umidade, Condição).
3.  **Armazenamento:** Salvamento incremental dos dados em formato estruturado (`history.csv`).
4.  **Visualização:** Interface interativa construída com **Streamlit**.

## 🚀 Tecnologias Utilizadas

* **Python 3.10+**
* **Streamlit** (Frontend e Dashboards)
* **Pandas** (Manipulação de Dataframes e CSV)
* **Requests** (Consumo de API REST)

## 📦 Como Rodar Localmente

1. Clone o repositório:
   ```bash
   git clone [https://github.com/SEU_USUARIO/NOME_DO_REPO.git](https://github.com/SEU_USUARIO/NOME_DO_REPO.git)
