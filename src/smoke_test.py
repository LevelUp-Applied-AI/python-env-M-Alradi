import pandas as pd

df = pd.read_csv("data/sample.csv")
print("Shape:", df.shape)
print(df.head())
print(df.describe())