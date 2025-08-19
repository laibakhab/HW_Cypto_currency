# app.py
import streamlit as st
from cypto_api import get_all_coins, get_coin_by_symbol

st.set_page_config(page_title="Crypto Dashboard", layout="wide")
st.title("📈 Real-Time Crypto Dashboard (Binance API)")
 
# Section 1: All Coins
st.header("📊 All Coins Price")
coins = get_all_coins() 
if coins:
    st.dataframe(coins)       
else:
    st.error("Unable to fetch coins.")

# Section 2: Specific Coin
st.header("🔍 Search By Symbol")
symbol = st.text_input("Enter coin symbol (e.g., BTCUSDT, ETHUSDT):")

if symbol:
    data = get_coin_by_symbol(symbol)
    if "error" in data:
        st.error("Invalid symbol or API error.")
    else:
        st.success(f"{symbol.upper()} Price: {data['price']} USDT")
