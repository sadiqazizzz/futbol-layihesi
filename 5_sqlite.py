import sqlite3
import pandas as pd

# Təmizlənmiş datanı oxuyuruq
df = pd.read_parquet("temiz_oyunlar.parquet")

# SQLite bazası yaradıb məlumatları ora yazırıq
conn = sqlite3.connect("futbol.db")
df.to_sql("oyunlar", conn, if_exists="replace", index=False)
conn.close()

print("Hazırdır! 'futbol.db' bazası yaradıldı və 6000 oyun ora yazıldı.")