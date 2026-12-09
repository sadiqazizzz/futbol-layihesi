import os
import time
import pandas as pd
import matplotlib.pyplot as plt

# 1. Təmizlənmiş datanı oxuyuruq
df = pd.read_parquet("temiz_oyunlar.parquet")

# 2. Eyni datanı 4 formatda yaddaşa yazırıq
df.to_csv("test.csv", index=False)
df.to_json("test.json", orient="records")
df.to_excel("test.xlsx", index=False)
df.to_parquet("test.parquet", index=False)

# 3. Ölçüləri (KB) hesablayırıq
csv_olcu = round(os.path.getsize("test.csv") / 1024, 1)
json_olcu = round(os.path.getsize("test.json") / 1024, 1)
excel_olcu = round(os.path.getsize("test.xlsx") / 1024, 1)
parquet_olcu = round(os.path.getsize("test.parquet") / 1024, 1)

# 4. Oxunma sürətlərini (millisaniyə) ölçürük
t = time.time(); pd.read_csv("test.csv"); csv_suret = round((time.time() - t) * 1000, 1)
t = time.time(); pd.read_json("test.json"); json_suret = round((time.time() - t) * 1000, 1)
t = time.time(); pd.read_excel("test.xlsx"); excel_suret = round((time.time() - t) * 1000, 1)
t = time.time(); pd.read_parquet("test.parquet"); parquet_suret = round((time.time() - t) * 1000, 1)

print("Ölçülər (KB) -> CSV:", csv_olcu, "| JSON:", json_olcu, "| Excel:", excel_olcu, "| Parquet:", parquet_olcu)
print("Sürətlər (ms) -> CSV:", csv_suret, "| JSON:", json_suret, "| Excel:", excel_suret, "| Parquet:", parquet_suret)

# 5. Qrafik 1: Ölçülər
adlar = ["CSV", "JSON", "Excel", "Parquet"]
plt.bar(adlar, [csv_olcu, json_olcu, excel_olcu, parquet_olcu])
plt.title("Fayl Ölçüləri (KB)")
plt.savefig("qrafik1.png")
plt.clf()

# 6. Qrafik 2: Oxunma sürəti
plt.bar(adlar, [csv_suret, json_suret, excel_suret, parquet_suret])
plt.title("Oxunma Sürəti (ms)")
plt.savefig("qrafik2.png")
plt.clf()

# 7. Qrafik 3: Liqalar üzrə qollar
df.groupby("liqa")["umumi_qol"].sum().plot(kind="bar")
plt.title("Liqalar üzrə Ümumi Qollar")
plt.savefig("qrafik3.png")

print("Hazırdır! 3 qrafik yaradıldı.")