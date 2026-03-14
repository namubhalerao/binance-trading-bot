from binance.client import Client

API_KEY = "AkvbENRVfMhP27CImeXD2dsnRB2W2lryckA2j7huuYfD7FrhtxPuE21DXrBIHPRu"
API_SECRET = "jddYqHCwCFjqqtB8DQFkbfsRz7AU2WVMsarJFyChZtXN99lKjwoazQ6QyoPuGalU"


def get_client():
    client = Client(API_KEY, API_SECRET)
    client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"
    return client