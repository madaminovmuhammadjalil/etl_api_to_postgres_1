import requests
import pandas as pd

def extract_data():
    url = "https://fakestoreapi.com/products"
    response = requests.get(url)
    response.raise_for_status()   # xato bo‘lsa to‘xtaydi
    data = response.json()

    df = pd.json_normalize(data)
    return df

extract_data()
