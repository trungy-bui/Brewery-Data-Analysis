import os
import requests
import psycopg2
import pandas as pd
from sqlalchemy import create_engine
from dotenv import load_dotenv
from db import engine

def clean_data(df):
    ##############################
    # Removing null values
    df.fillna({ 'address_1': 'None', 'address_2': 'None', 'address_3': 'None', 'longitude': 0, 'latitude': 0, 'phone': 0, 'website_url': 'None', 'street': 'None' }, inplace=True)

    ##############################
    # Dropping columns we don't need
    df.drop(columns=['address_2', 'address_3'], axis=1, inplace=True)

    ##############################
    # Filtering strings
    df['city'] = df['city'].str.strip()

    ##############################
    # Removing outliers
    df = df[~(df['longitude'] < -140)]
    df = df[df['longitude']!=0]
    

    return df
    

if __name__ == "__main__":
    clean_df = pd.read_sql_query("""SELECT * FROM brewery_companies""", engine)
    clean_df = clean_data(clean_df)
    clean_df.to_sql('clean_brewery_data', engine, if_exists='replace', index=False)