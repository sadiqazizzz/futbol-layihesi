import pandas as pd

# 4 fərqli formatdakı faylı oxuyuruq
df1 = pd.read_csv("oyunlar1.csv")
df2 = pd.read_json("oyunlar2.json")
df3 = pd.read_excel("oyunlar3.xlsx")
df4 = pd.read_parquet("oyunlar4.parquet")

print("CSV sətir sayı:", len(df1))
print("JSON sətir sayı:", len(df2))
print("Excel sətir sayı:", len(df3))
print("Parquet sətir sayı:", len(df4))