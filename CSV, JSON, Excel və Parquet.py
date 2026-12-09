import numpy as np
import pandas as pd

np.random.seed(1)
komandalar = ["Real Madrid", "Barcelona", "Arsenal", "Liverpool", "Bayern", "Inter"]
liqalar = ["Premier League", "La Liga", "Serie A", "Bundesliga"]

# 6000 sətirlik sadə futbol cədvəli
df = pd.DataFrame({
    "oyun_id": range(1, 6001),
    "liqa": np.random.choice(liqalar, 6000),
    "ev_komanda": np.random.choice(komandalar, 6000),
    "sefer_komanda": np.random.choice(komandalar, 6000),
    "ev_qol": np.random.randint(0, 5, 6000),
    "sefer_qol": np.random.randint(0, 4, 6000),
    "azarkes": np.random.randint(15000, 80000, 6000).astype(float)
})

# Təmizləməni göstərmək üçün bir az boşluq və təkrarlanan sətir qoyuruq
df.loc[5:15, "azarkes"] = np.nan

# 4 fərqli formatda (hər birinə 1500 sətir) yaddaşa yazırıq
df.iloc[:1500].to_csv("oyunlar1.csv", index=False)
df.iloc[1500:3000].to_json("oyunlar2.json", orient="records")
df.iloc[3000:4500].to_excel("oyunlar3.xlsx", index=False)

# 4-cü hissəyə 20 təkrarlanan sətir də əlavə edib Parquet kimi yazırıq
df_parquet = pd.concat([df.iloc[4500:6000], df.iloc[:20]])
df_parquet.to_parquet("oyunlar4.parquet", index=False)

print("Hazırdır! 4 fayl yaradıldı.")