from binance.client import Client
import time

API_KEY = "IKYfplcHarRtYbU7RG9kFkJEV7gIDm2A5xvjuzZAuVoJ8oXoAjmE54eCTlW0PTEn"
API_SECRET = "yC0PyCAGfTV6LMzj99jChVDGiRu0gt7EXnzPG3tdrFj53SdwiNbZ51hEAxMu5TXj"

client = Client(API_KEY, API_SECRET)

# Binance Futures Testnet URL
client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

# Synchronize server time
server_time = client.get_server_time()

client.timestamp_offset = server_time["serverTime"] - int(time.time() * 1000)

def get_client():
    return client
