# DOMINION: GÖREV 🏆

![Görev Durum Rozeti](https://img.shields.io/badge/Görev-Standart-brightgreen)

Yarışmalarda sadece aracın çalışması yetmez; taşıdığı değerli sensörleri ve karmaşık algoritmalardan oluşan "beyni" görev sonunda yüzeye sağlam çıkarmak asıl zaferdir.

## 🏹 1. Görev Stratejileri
- **Hassas İcra**: Kapılardan santimetrik payla geçme ve nesne bırakma görevleri için PID kontrol döngülerinin optimizasyonu.
- **Mekanik Senkronizasyon**: Yazılımın nesneyi merkezlemesi ile mekanik tetikleyicinin (torpido/kol) milisaniyeler içindeki uyumu.

## 🛡️ 2. Hata Yönetimi (Fail-Safe)
Sualtı robotiklerinde "planlanmasa da olan" durumlar kuraldır:
- **Watchdog Timer (WDT)**: İşlemci kilitlendiği anda sistemi resetleyen dijital bekçi köpeği.
- **Fail-Safe Yüzey Protokolü**: Kritik hata durumunda (düşük voltaj, sızıntı) aracın yerini belirten GPS, LED çakar ve akustik pinger aktivasyonu.
- **Bırakma Ağırlığı (Drop Weight)**: Mekanik olarak bırakılan ağırlıklarla pozitif batmazlık zorlaması.

## 📋 3. Operasyonel Kontrol Listesi (Checklist)
Sualtı robotiği disiplininde operasyon yönetimi:
- [ ] **Batarya**: Hücre voltajları dengeli mi?
- [ ] **Sızdırmazlık**: Konnektörler torklandı mı ve O-ringler yağlandı mı?
- [ ] **Veri**: SD kart formatlandı mı ve telemetri bağlantısı var mı?

---

## 🔱 4. Deri̇n Deni̇z Egemenliği (Stratejik Hedefler)
OpenAUV için görev, sadece parkuru tamamlamak değil, egemenlik alanını otonom olarak genişletmektir.
- **Kesintisiz Otonomi**: Manuel müdahale olmadan 12+ saat operasyon kabiliyeti.
- **Akustik Görünmezlik**: Motor gürültüsünü minimize eden akışkan dinamiği.
- **Veri Güvenliği**: Sualtı iletişiminde uçtan uca şifreleme ve otonom veri imha protokolleri.

---
*OpenAUV Mühendislik Standartları - Stratejik Görev Bölümü*
