import os
import string
import pickle
import pandas as pd
from TurkishStemmer import TurkishStemmer
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score

# ---------------------------------------------------------
# 1. Metin İşleme Fonksiyonları (main.py ile birebir aynı)
# ---------------------------------------------------------
def clean_and_stem_for_eval(text):
    stemmer = TurkishStemmer()
    # Küçük harfe çevir ve stringe dönüştür
    text = str(text).lower()
    # Noktalama işaretlerini kaldır
    text = "".join(c for c in text if c not in string.punctuation)
    # Rakamları kaldır
    text = "".join(c for c in text if not c.isdigit())
    # Kök ayırma (Stemming)
    words = text.split()
    return " ".join([stemmer.stem(word) for word in words])

def evaluate_external_test():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    
    # Dosya yolları
    TEST_FILE = os.path.join(BASE_DIR, "test_uyarlanmis.csv")
    MODEL_PATH = os.path.join(BASE_DIR, "model.pkl")
    VEC_PATH = os.path.join(BASE_DIR, "vectorizer.pkl")

    # Gerekli dosyaların kontrolü
    if not os.path.exists(MODEL_PATH) or not os.path.exists(VEC_PATH):
        print("Hata: model.pkl veya vectorizer.pkl bulunamadı! Önce main.py'yi çalıştırın.")
        return

    # 2. Modeli ve Vektörleştiriciyi Yükle
    with open(MODEL_PATH, "rb") as f:
        model = pickle.load(f)
    with open(VEC_PATH, "rb") as f:
        vectorizer = pickle.load(f)

    # 3. Test Verisini Oku
    print(f"'{TEST_FILE}' okunuyor...")
    df = pd.read_csv(TEST_FILE)

    # 4. Veriyi Hazırla (Ön İşleme)
    print("Metinler temizleniyor ve köklerine ayrılıyor (Stemming)...")
    X_processed = df["text"].apply(clean_and_stem_for_eval)

    # Etiket Eşleştirme (main.py'deki Durum sütunuyla aynı: 0, 1, 2)
    label_map = {"Olumsuz": 0, "Nötr": 1, "Olumlu": 2}
    y_true = df["label"].map(label_map)

    # 5. Tahmin Yap
    print("Tahminler yapılıyor...")
    X_vec = vectorizer.transform(X_processed)
    y_pred = model.predict(X_vec)

    # 6. Sonuçları Raporla
    print("\n" + "="*40)
    print("   DIŞ TEST VERİSİ DEĞERLENDİRME RAPORU")
    print("="*40)
    print(f"Toplam Örnek Sayısı: {len(y_true)}")
    print(f"Genel Doğruluk (Accuracy): %{accuracy_score(y_true, y_pred)*100:.2f}")
    print("\nDetaylı Sınıflandırma Raporu:")
    print(classification_report(y_true, y_pred, target_names=["Olumsuz", "Nötr", "Olumlu"], digits=4))
    
    print("Karmaşıklık Matrisi (Confusion Matrix):")
    print(confusion_matrix(y_true, y_pred))
    print("="*40)

if __name__ == "__main__":
    evaluate_external_test()