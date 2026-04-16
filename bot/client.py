import os
from binance.client import Client
from dotenv import load_dotenv

load_dotenv()

def get_client():
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    # ✅ Enable Futures Testnet properly
    client = Client(api_key, api_secret, testnet=True)

    # Override futures URL explicitly
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

    return client