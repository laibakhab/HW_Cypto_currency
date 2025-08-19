# crypto_api.py

import requests

def get_all_coins():
    url = "https://api.binance.com/api/v3/ticker/price"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return []

def get_coin_by_symbol(symbol):
    url = f"https://api.binance.com/api/v3/ticker/price?symbol={symbol.upper()}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return {"error": "Invalid Symbol"}
