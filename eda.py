import pandas as pd
df = pd.read_csv("hasil_scrapping.csv")
print(df.head())
print(df.info())
print(df.isnull().sum())