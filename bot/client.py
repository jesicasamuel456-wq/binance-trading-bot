from binance.client import Client
import time

API_KEY = "YOUR_API_KEY"
API_SECRET = "YOUR_SECRET_KEY"

client = Client(API_KEY, API_SECRET)

# Binance Futures Testnet URL
client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

# Synchronize server time
server_time = client.get_server_time()

client.timestamp_offset = server_time["serverTime"] - int(time.time() * 1000)

def get_client():
    return client
