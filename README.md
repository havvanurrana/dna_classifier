# DNA Sequence Classifier

Bu proje, basit DNA dizilerini sınıflandırmak için geliştirilmiş bir makine öğrenmesi modelidir.  
Sentetik olarak üretilmiş DNA dizilerinden *Healthy* (sağlıklı) ve *Mutant* (mutasyonlu) sınıflarını ayırır.  

## Kullanılan Teknolojiler
- Python
- scikit-learn
- CountVectorizer (n-gram analizi)

## Nasıl Çalışır?
1. Sentetik DNA dizileri üretilir (A, T, C, G bazlarından).
2. `CountVectorizer` ile diziler sayısal vektörlere dönüştürülür.
3. Logistic Regression modeli ile sınıflandırma yapılır.
4. Accuracy ve classification report çıktısı alınır.

## Örnek Çıktı
```python

0.8875
              precision    recall  f1-score   support

     healthy       0.89      0.91      0.90        44
      mutant       0.89      0.86      0.87        36

    accuracy                           0.89        80
   macro avg       0.89      0.89      0.89        80
weighted avg       0.89      0.89      0.89        80
```


