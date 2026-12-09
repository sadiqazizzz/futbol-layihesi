import pandas as pd

# 1. 4 faylı yükləyib birləşdiririk
df1 = pd.read_csv("oyunlar1.csv")
df2 = pd.read_json("oyunlar2.json")
df3 = pd.read_excel("oyunlar3.xlsx")
df4 = pd.read_parquet("oyunlar4.parquet")

df = pd.concat([df1, df2, df3, df4], ignore_index=True)

print("Təmizləmədən əvvəl sətir sayı:", len(df))
print("Boş dəyərlər:\n", df.isnull().sum())
print("Təkrarlanan sətirlər:", df.duplicated(subset=["oyun_id"]).sum())

# 2. Təkrarlanan sətirləri silirik
df = df.drop_duplicates(subset=["oyun_id"])

# 3. Boş dəyərləri median ilə doldururuq
df["azarkes"] = df["azarkes"].fillna(df["azarkes"].median())

# 4. Məlumat tipini düzəldirik (azarkeş sayını tam ədədə çeviririk)
df["azarkes"] = df["azarkes"].astype(int)

# 5. Ümumi qol sütunu əlavə edirik
df["umumi_qol"] = df["ev_qol"] + df["sefer_qol"]

print("\n--- TƏMİZLƏMƏDƏN SONRA ---")
print("Yekun sətir sayı:", len(df))
print("Boş dəyərlər:\n", df.isnull().sum())
print("Məlumat tipləri:\n", df.dtypes)

# Təmizlənmiş datanı yadda saxlayırıq
df.to_parquet("temiz_oyunlar.parquet", index=False)
print("\nHazırdır! 'temiz_oyunlar.parquet' yaradıldı.")