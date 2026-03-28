# app.py — Crypto Market Analyzer (with logos and sortable numeric columns)

import time
import requests
import pandas as pd
import plotly.express as px
import streamlit as st
from requests.adapters import HTTPAdapter, Retry

def get_session():
    session = requests.Session()
    retries = Retry(total=3, backoff_factor=2,
                    status_forcelist=[429,500,502,503,504],
                    allowed_methods=["GET"])
    adapter = HTTPAdapter(max_retries=retries)
    session.mount("https://", adapter)
    return session

session = get_session()

st.set_page_config(page_title="Crypto Market Analyzer", layout="wide")

st.sidebar.title("⚙️ Settings")
vs_currency = st.sidebar.selectbox("Price Currency", ["usd","eur","inr"], index=0)
top_n = st.sidebar.slider("Number of coins to fetch", 50, 250, 200, 50)

if "last_run" not in st.session_state:
    st.session_state.last_run = time.time()
else:
    if time.time() - st.session_state.last_run >= 10:
        st.session_state.last_run = time.time()
        st.rerun()

@st.cache_data(ttl=10)
def get_market(vs: str, per_page: int) -> pd.DataFrame:
    url = "https://api.coingecko.com/api/v3/coins/markets"
    params = dict(vs_currency=vs, order="market_cap_desc", per_page=per_page,
                  page=1, sparkline=False,
                  price_change_percentage="1h,24h,7d")
    res = session.get(url, params=params, timeout=10)
    res.raise_for_status()
    return pd.DataFrame(res.json())

data = get_market(vs_currency, top_n)
if data.empty:
    st.error("No data fetched from CoinGecko")
    st.stop()

search_term = st.text_input("🔎 Search coin by name or symbol").strip().lower()
if search_term:
    filtered = data[(data["name"].str.lower().str.contains(search_term)) |
                    (data["symbol"].str.lower().str.contains(search_term))].copy()
else:
    filtered = data.copy()

if filtered.empty:
    st.info("No coins match your search.")
    st.stop()

filtered["NameWithLogo"] = (
    "<img src='" + filtered["image"] + "' width='25' style='vertical-align:middle;margin-right:8px'>"
    + filtered["name"]
)

disp = filtered[["market_cap_rank","NameWithLogo","symbol",
                 "current_price","price_change_percentage_24h_in_currency",
                 "market_cap"]].copy()

disp.columns = ["Rank","Name","Symbol",f"Price ({vs_currency.upper()})",
                "24h %","Market Cap"]

st.title("📊 Real‑Time Cryptocurrency Market Analyzer")

names_to_id = dict(zip(filtered["name"], filtered["id"]))
selected_coin = st.selectbox("Select a coin to view details", list(names_to_id.keys()))
if st.button("Open Details"):
    st.session_state["coin"] = names_to_id[selected_coin]
    st.session_state["vs_currency"] = vs_currency
    st.switch_page("pages/1_Coin_Details.py")

st.markdown("<h4>📈 Market Overview</h4>", unsafe_allow_html=True)
st.write(disp.to_html(escape=False, index=False), unsafe_allow_html=True)

st.subheader("💹 Current Prices of Displayed Coins")
fig = px.line(filtered, x="name", y="current_price", markers=True,
              labels={"name":"Coin","current_price":f"Price ({vs_currency.upper()})"})
fig.update_layout(hovermode="x unified", showlegend=False)
st.plotly_chart(fig, use_container_width=True)

st.caption("⏱️ Auto-refresh every 10 s · Data from CoinGecko · Built with Streamlit")
