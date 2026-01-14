import streamlit as st
import requests
from datetime import datetime

st.set_page_config(
    page_title="Clima",
    layout="centered"
)

st.title("🌍 Painel Clima")


# Clima Atual

st.subheader("🌤️ Clima Atual")

cidade = st.text_input("Digite a cidade", "Natal")

if st.button("Consultar clima"):
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={cidade}&count=1"
    geo_resp = requests.get(geo_url)

    if geo_resp.status_code == 200 and geo_resp.json().get("results"):
        lat = geo_resp.json()["results"][0]["latitude"]
        lon = geo_resp.json()["results"][0]["longitude"]

        clima_url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={lat}&longitude={lon}&current_weather=true"
        )
        clima_resp = requests.get(clima_url)

        if clima_resp.status_code == 200:
            clima = clima_resp.json()["current_weather"]
            st.metric("🌡️ Temperatura (°C)", clima["temperature"])
            st.metric("💨 Vento (km/h)", clima["windspeed"])
            st.caption(f"🕒 Atualizado em {datetime.now().strftime('%d/%m/%Y %H:%M')}")
        else:
            st.error("Erro ao consultar clima")
    else:
        st.warning("Cidade não encontrada")

# Rodapé

st.divider()
st.caption("App de teste em Streamlit                   •                     Gustavo Cardoso                      •       2026")
