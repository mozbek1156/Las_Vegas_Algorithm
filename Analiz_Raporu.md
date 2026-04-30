# DENEYSEL ANALİZ VE MATEMATİKSEL İSPAT RAPORU

## 1. Giriş
Bu rapor, 5240505089 numaralı öğrenci tarafından hazırlanan Las Vegas randomize algoritması projesinin teorik ve deneysel sonuçlarını içermektedir.

## 2. Matematiksel İspat ve Teorik Beklenti
Las Vegas algoritmasında, hedef elemanı bulana kadar yapılan deneme sayısı geometrik dağılım göstermektedir.

**Parametreler:**
- Toplam Eleman Sayısı ($n$): 1.000.000
- Koşulu Sağlayan Eleman Sayısı ($m$): 142.402
- Başarı Olasılığı ($p$): $m/n = 0,142402$

**Beklenen Adım Sayısı ($E[X]$) Hesabı:**
Geometrik dağılımda beklenen değer:
$$E[X] = \frac{1}{p}$$
$$E[X] = \frac{1}{0,142402} \approx 7,02$$

Bu hesaplamaya göre, algoritmanın hedef elemanı bulması için ortalama **7,02** adım atması beklenmektedir.

## 3. Deneysel Sonuçlar (100 Çalıştırma)
Algoritma 100 kez ardışık olarak çalıştırılmış ve aşağıdaki istatistiksel veriler elde edilmiştir:

- **Ortalama Adım Sayısı:** 8,30
- **Minimum Adım Sayısı:** 1
- **Maksimum Adım Sayısı:** 32
- **Ortalama Çalışma Süresi:** 0,00000468 saniye

## 4. Zaman Analizi ve Standart Sapma
Deneyler sonucunda elde edilen zaman standart sapması: **0,00000478**

**Yorum:**
Standart sapmanın ortalama süreye bu kadar yakın olması, rastgeleliğin çalışma süresi üzerindeki etkisini net bir şekilde ispatlamaktadır. Las Vegas algoritmalarında doğruluk kesin olsa da, her çalıştırmada farklı sayıda adım atılması (1 ile 32 arası) sürenin değişkenliğini (varyansını) artırmaktadır.

## 5. Karşılaştırma ve Sonuç
Teorik beklenen adım sayısı (7,02) ile deneysel ortalama (8,30) birbirine oldukça yakındır. Aradaki küçük fark, 100 iterasyonluk örneklem büyüklüğünden kaynaklanmaktadır; iterasyon sayısı arttıkça bu değer 7,02'ye daha fazla yaklaşacaktır. Deney, algoritmanın teorik modeliyle tutarlı olduğunu ispatlamıştır.
