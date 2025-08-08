#Fetch from mongodb
import pandas as pd
from config import collection

def fetch_data():
    data= list(collection.find())
    if not data:
        return pd.DataFrame()
    df = pd.DataFrame(data)
    df.drop(columns=["_id"],inplace= True)
    return df

    