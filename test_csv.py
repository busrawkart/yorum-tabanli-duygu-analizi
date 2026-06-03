import pandas as pd

# Dosyayı oku
df = pd.read_csv("6k_absa_test.csv")

def aggregate_label(polarity_cell):
    if pd.isna(polarity_cell):
        return "Nötr"

    # string temizleme
    s = str(polarity_cell).lower()

    # köşeli parantez ve tırnakları temizle
    s = s.replace("[", "").replace("]", "").replace("'", "").replace('"', "")

    # parçala
    polarities = [p.strip() for p in s.split(",") if p.strip()]

    # --- YENİ MANTIK (Model ile Uyumlu) ---
    # Eğer cümlede HEM pozitif HEM negatif bir özellik varsa, 
    # modelimiz bunu "Nötr" (1) kabul edecek şekilde eğitildi.
    if "negative" in polarities and "positive" in polarities:
        return "Nötr"
    
    # Sadece negatif varsa
    elif "negative" in polarities:
        return "Olumsuz"
    
    # Sadece pozitif varsa
    elif "positive" in polarities:
        return "Olumlu"
    
    # Hiçbiri yoksa veya boşsa
    else:
        return "Nötr"

# Veriyi dönüştür
test_df = pd.DataFrame({
    "text": df["text"].astype(str),
    "label": df["polarity"].apply(aggregate_label)
})

# Dosyayı kaydet
test_df.to_csv(
    "test_uyarlanmis.csv",
    index=False,
    encoding="utf-8-sig"
)

print("test_uyarlanmis.csv başarıyla model mantığına göre oluşturuldu.")
print("\nYeni Sınıf Dağılımı:")
print(test_df["label"].value_counts())