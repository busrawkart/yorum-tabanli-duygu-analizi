import pandas as pd
import ast

df = pd.read_csv("6k_absa_train.csv")

def map_polarity(polarity_str):
    try:
        s = str(polarity_str).strip()

        # Eğer '[' var ama ']' yoksa, kapat
        if s.startswith("[") and not s.endswith("]"):
            s = s + "]"

        polarities = ast.literal_eval(s)

        if not polarities:
            return 1  # Nötr

        if all(p == "positive" for p in polarities):
            return 2  # Olumlu
        elif all(p == "negative" for p in polarities):
            return 0  # Olumsuz
        else:
            return 1  # Nötr (karışık)

    except Exception:
        # Hâlâ okunamıyorsa
        return 1  # Nötr


df["Durum"] = df["polarity"].apply(map_polarity)
df["Metin"] = df["text"]

final_df = df[["Metin", "Durum"]]

final_df.to_csv(
    "absa_uyarlanmis.csv",
    sep=";",
    index=False,
    encoding="utf-8"
)

print("absa_uyarlanmis.csv başarıyla oluşturuldu.")
