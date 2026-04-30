# Rastgele Algoritmalar Deney ve Analizi (Las Vegas Yaklaşımı)

Bu proje, bir veri seti içerisindeki özel elemanların tespit edilmesinde kullanılan Las Vegas randomize algoritmasının zaman karmaşıklığı ve performans analizini amaçlamaktadır.

## 🎓 Öğrenci Bilgileri
- **Öğrenci No:** 5240505089
- **Algoritma Tipi:** Las Vegas (Son iki hane: 89 - Tek)
- **Veri Boyutu ($n$):** $10^6$ (Son hane: 9 > 5)
- **Seed Değeri:** 5240505089

## 🚀 Proje İçeriği
Bu çalışmada, rastgele üretilmiş 1 milyon elemanlı bir dizi üzerinde `x % 7 == 3` koşulunu sağlayan elemanlar aranmıştır. 

### Teorik Analiz
- **Dizideki Toplam Eleman ($n$):** 1.000.000
- **Koşulu Sağlayan Eleman Sayısı ($m$):** 142.402
- **Başarı Olasılığı ($p = m/n$):** 0,142402
- **Teorik Beklenen Adım Sayısı ($E[X] = 1/p$):** 7,02

### Deneysel Bulgular (100 Çalıştırma Sonucu)
- **Ortalama Adım Sayısı:** 8,30
- **Minimum Adım Sayısı:** 1
- **Maksimum Adım Sayısı:** 32
- **Ortalama Çalışma Süresi:** 0,00000374 saniye
- **Zaman Standart Sapması:** 0,00000360 saniye

## 🛠️ Kurulum ve Çalıştırma
Projeyi kendi ortamınızda test etmek için:
```bash
# Bağımlılıkları yükleyin
pip install numpy

# Algoritmayı çalıştırın
python las_vegas_analysis.py
```

## 📁 Dosya Yapısı
- `las_vegas_analysis.py`: Algoritmanın ana kaynak kodu.
- `Analiz_Raporu.md`: Matematiksel ispat ve detaylı deneysel sonuçlar (Ödev raporu).
- `README.md`: Proje genel bilgilendirmesi.
- `requirements.txt`: Gerekli kütüphaneler (numpy).
- `.gitignore`: Gereksiz dosyaları engelleme dosyası.

## 📊 Özet Analiz
Deneysel sonuçlar, teorik olarak hesaplanan $E[X]$ değeri ile tutarlılık göstermektedir. Las Vegas algoritması her iterasyonda doğru sonucu bulmuş, ancak sonuç bulma süresi rastlantısal olarak değişmiştir. Detaylı analiz için [Analiz_Raporu.md](Analiz_Raporu.md) dosyasını inceleyebilirsiniz.
