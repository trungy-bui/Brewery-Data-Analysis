# Importing packages
import os
import requests
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
from db import engine

data_url = 'https://commercejs.com'

def load_breweries():
    headers = {
    "Content-Type": "application/json"
}
    request = requests.get(data_url, headers)
    if request.status_code == 200:
        json = request.json()
        return pd.DataFrame(json)
    else:
        print("Failed to fetch breweries")
        return pd.DataFrame([])

# Ingest into the PG Database
if __name__ == "__main__":
    df = load_breweries()
    print(df)
    # df.to_sql(name='brewery_companies', con=conn, if_exists='replace', index=False)