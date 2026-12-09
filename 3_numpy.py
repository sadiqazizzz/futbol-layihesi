import numpy as np
import pandas as pd

# Faylları yükləyib birləşdiririk
df1 = pd.read_csv("oyunlar1.csv")
df2 = pd.read_json("oyunlar2.json")
df3 = pd.read_excel("oyunlar3.xlsx")
df4 = pd.read_parquet("oyunlar4.parquet")

df = pd.concat([df1, df2, df3, df4])

# NumPy massivlərinə çeviririk
ev_qol = df["ev_qol"].to_numpy()
azarkes = df["azarkes"].to_numpy()

print("--- Ev Qolları Statistikası ---")
print("Orta:", round(np.mean(ev_qol), 2))
print("Median:", np.median(ev_qol))
print("Standart kənarlaşma:", round(np.std(ev_qol), 2))

print("\n--- Azarkeş Sayı Statistikası ---")
print("Orta:", round(np.nanmean(azarkes), 0))
print("Median:", np.nanmedian(azarkes))
print("Standart kənarlaşma:", round(np.nanstd(azarkes), 0))