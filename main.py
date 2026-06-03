import os
import string
import pickle
import pandas as pd
from math import exp
from TurkishStemmer import TurkishStemmer # Snowball yerine Türkçe destekli kütüphane

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report

# -----------------------------
# Metin temizleme ve Kök Ayırma
# -----------------------------
def remove_punctuation(text):
    return "".join(c for c in text if c not in string.punctuation)

def remove_numeric(text):
    return "".join(c for c in text if not c.isdigit())

def stem_text(text):
    # Türkçe için özel kök ayırıcı nesnesi oluşturuluyor
    stemmer = TurkishStemmer()
    words = text.split()
    # Her kelimeyi köküne indirger (Örn: 'odalar' -> 'oda')
    return " ".join([stemmer.stem(word) for word in words])

# -----------------------------
# GUI ve dış kullanım için
# -----------------------------
def predict_from_text(text):
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    # Kaydedilen model ve vektörleştiriciyi yükle
    with open(os.path.join(BASE_DIR, "model.pkl"), "rb") as f:
        model = pickle.load(f)

    with open(os.path.join(BASE_DIR, "vectorizer.pkl"), "rb") as f:
        vectorizer = pickle.load(f)

    # Kullanıcıdan gelen metni de aynı temizlik ve kök ayırma işleminden geçir
    text = text.lower()
    text = remove_punctuation(text)
    text = remove_numeric(text)
    text = stem_text(text)

    X = vectorizer.transform([text])
    predicted_class = model.predict(X)[0]

    # Güven skoru hesaplama
    scores = model.decision_function(X)[0]
    score = max(abs(s) for s in scores)
    confidence = 1 / (1 + exp(-score)) * 100

    if predicted_class == 0:
        sentiment = "Olumsuz"
    elif predicted_class == 1:
        sentiment = "Nötr"
    else:
        sentiment = "Olumlu"

    if confidence < 60:
        sentiment += " (Kararsız)"

    return sentiment, confidence

# -----------------------------
# Ana program (CLI + eğitim)
# -----------------------------
def main(train_model=True):
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

    if train_model:
        print("Model eğitiliyor (TurkishStemmer aktif)...\n")

        # Veri setini oku
        df = pd.read_csv(os.path.join(BASE_DIR, "absa_uyarlanmis.csv"), sep=";")

        # Temizleme ve Kök Ayırma işlemleri (Data Preprocessing)
        df["comment"] = df["Metin"].astype(str).str.lower()
        df["comment"] = df["comment"].apply(remove_punctuation)
        df["comment"] = df["comment"].apply(remove_numeric)
        df["comment"] = df["comment"].apply(stem_text) # Kök ayırma burada uygulanıyor

        X = df["comment"]
        y = df["Durum"]

        # Veriyi eğitim ve test olarak ayır
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )

        # Kelimeleri TF-IDF vektörlerine dönüştür
        vectorizer = TfidfVectorizer(max_features=5000, ngram_range=(1, 2),min_df=2)
        X_train_vec = vectorizer.fit_transform(X_train)
        X_test_vec = vectorizer.transform(X_test)

        # SVM modelini eğit
        model = LinearSVC(class_weight="balanced",C=0.7)
        model.fit(X_train_vec, y_train)

        # Sonuçları raporla
        y_pred = model.predict(X_test_vec)
        print("Sınıflandırma Raporu:\n")
        print(classification_report(y_test, y_pred))

        # Modeli ve vektörleştiriciyi diske kaydet
        with open(os.path.join(BASE_DIR, "model.pkl"), "wb") as f:
            pickle.dump(model, f)
        with open(os.path.join(BASE_DIR, "vectorizer.pkl"), "wb") as f:
            pickle.dump(vectorizer, f)

        print("\nEğitim tamamlandı.")

    else:
        # Tahmin modu (CLI)
        print("Çıkmak için 'çık' veya 'exit' yazınız.\n")
        while True:
            text = input("Bir metin giriniz: ")
            if text.lower() in ["çık", "exit","q"]: break
            if not text.strip(): continue
            sentiment, confidence = predict_from_text(text)
            print(f"Duygu: {sentiment} | Güven: %{confidence:.2f}\n")

if __name__ == "__main__":
    # Modeli yeni yöntemle eğitmek için True yapın
    main(train_model=True)