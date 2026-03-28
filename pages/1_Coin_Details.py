# pages/1_Coin_Details.py

import time
import requests
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Coin Details", layout="wide")

if "coin" not in st.session_state:
    st.warning("Please select a coin first.")
    st.stop()

coin_id = st.session_state["coin"]
vs_currency = st.session_state["vs_currency"]

st.title(f"📈 {coin_id.capitalize()} Details")

@st.cache_data(ttl=10)
def get_history(coin, vs):
    url = f"https://api.coingecko.com/api/v3/coins/{coin}/market_chart"
    res = requests.get(url, params={"vs_currency": vs, "days": "1"})
    res.raise_for_status()
    data = res.json()["prices"]
    df = pd.DataFrame(data, columns=["timestamp", "price"])
    df["time"] = pd.to_datetime(df["timestamp"], unit="ms")
    return df

df = get_history(coin_id, vs_currency)

fig = px.line(df, x="time", y="price", title=f"{coin_id.capitalize()} Price (24h)")
st.plotly_chart(fig, use_container_width=True)
