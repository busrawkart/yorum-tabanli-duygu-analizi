// GEREKSİNİMLER //
- Python 3.9+
- pandas
- scikit-learn
- TurkishStemmer

===============================

// ÇALIŞTIRMA //
- Model eğitimi ve tahmin işlemleri için main.py çalıştırılır.
- Grafiksel arayüz kullanımı için arayuz.exe dosyası çalıştırılabilir.
- Değerlendirme sonuçları degerlendirme.py dosyası ile elde edilir.

==============================

// DOSYA İŞLEVLERİ //

*Python Dosyaları*
--main.py--
	Metin ön işleme işlemlerini gerçekleştirir
	Modeli eğitir (model.pkl)
	Eğitilen modeli ve vektörleştiriciyi(vectorizer.pkl) diske kaydeder
	Kullanıcıdan alınan metinler için duygu tahmini yapar
--absa_to_csv.py--
	Model eğitiminde kullanılacak ham veri dosyasını(6k_absa_train.csv) okur
	Yorum metinlerini temiz ve tek satırlık hale getirir
	Duygu etiketlerini sayısal sınıflara dönüştürür
	Çıktıyı CSV formatında kaydeder (absa_uyarlanmis.csv)
--test_csv.py--
	Modelin test edilmesinde kullanılacak ham veri dosyasını(6k_absa_test.csv) okur
	Yorum metinlerini temiz ve tek satırlık hale getirir
	Duygu etiketlerini sayısal sınıflara dönüştürür
	Çıktıyı CSV formatında kaydeder (test_uyarlanmis.csv)
--değerlendirme.py--
	Eğitilmiş modeli (model.pkl) ve TF-IDF vektörleştiriciyi (vectorizer.pkl) yükler
	Test veri setini modele uygular
	Tahmin edilen sınıflar ile gerçek etiketleri karşılaştırır
	Performans ölçütlerini hesaplar ve ekrana yazdırır: Accuracy, Precision, Recall, F1-score, Confusion Matrix
	Bu çıktılar, modelin güçlü ve zayıf yönlerinin analiz edilmesini sağlar.

------------------------------

*CSV Dosyaları*
--6k_absa_train.csv--
	6K ABSA Train veri seti ham veri olarak kullanılmıştır
	Ham veriler absa_to_csv.py ile işlenmiştir
	İşlenmiş veri, absa_uyarlanmis.csv dosyasına dönüştürülmüştür
	Kaynak: Yıldırım, K. B. 2025. 6K Turkish ABSA Dataset [Data set]. GitHub.
--6k_absa_test.csv--
	6K ABSA Test veri seti ham veri olarak kullanılmıştır
	Ham veriler test_csv.py ile işlenmiştir
	İşlenmiş veri, test_uyarlanmis.csv dosyasına dönüştürülmüştür
	Kaynak: Yıldırım, K. B. 2025. 6K Turkish ABSA Dataset [Data set]. GitHub.
--absa_uyarlanmis.csv--
	6K ABSA Train ham duygu verilerinin; temizlenmiş, standartlaştırılmış hale getirilmiş nihai veri setidir.
	Model eğitiminde doğrudan kullanılan veri kaynağıdır.
--test_uyarlanmis.csv--
	6K ABSA Test ham duygu verilerinin; temizlenmiş, standartlaştırılmış hale getirilmiş nihai veri setidir.
	Modelin testinde doğrudan kullanılan veri kaynağıdır.

------------------------------

*Python Pickle Dosyaları*
--model.pkl--
	Eğitilmiş Linear Support Vector Machine (LinearSVC) modelini içerir
	Modelin her çalıştırmada yeniden eğitilmesine gerek kalmadan kullanılmasını sağlar
	Tahmin (prediction) aşamasında doğrudan yüklenerek hızlı sonuç üretilmesine olanak tanır
--vectorizer.pkl--
	TF-IDF tabanlı öznitelik çıkarım yapısını içerir
	Eğitim sırasında öğrenilen kelime ve n-gram yapısını saklar
	Tahmin aşamasında yeni metinlerin, eğitim verisiyle tutarlı biçimde temsil edilmesini sağlar

-------------------------------

*Çalıştırılabilir Program Dosyası*
--arayuz.exe--
	Python ile geliştirilen GUI uygulamasının paketlenmiş halidir
	Eğitilmiş model dosyalarını (.pkl) kullanır
	Python yüklü olmayan Windows sistemlerde de çalışabilir

------------------------------

*Text Dosyaları*
--READ_ME.txt--
	Projedeki dosyaların yapısı ve ne amaçla kullanıldığı hakkında genel bilgi içerir
	Projenin nasıl çalıştırılacağını açıklar

