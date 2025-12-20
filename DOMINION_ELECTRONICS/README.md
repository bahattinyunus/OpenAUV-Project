# DOMINION: ELECTRONICS ⚡

![Electronics Banner](../_ASSETS/electronics_banner.png)

Donanım katmanında hata payı çok düşüktür; su altındaki kısa devre aracın kaybına yol açabilir.

## 🧠 Ana İşlemciler ve Aviyonik
- **Beyin**: NVIDIA Jetson Nano / Orin (Yapay Zeka ve Görüntü İşleme).
- **Sinir Sistemi**: Pixhawk veya Arduino/STM32 (Düşük seviyeli motor kontrolü).
- **Termal Yönetim**: İşlemcilerin ürettiği ısıyı alüminyum gövdeye transfer ederek su soğutmalı radyatör etkisi yaratma.

## 📡 Sensör Sistemi
- **Barometre (MS5837)**: Milimetrik hassasiyette derinlik (Z ekseni) ölçümü.
- **IMU (BNO055)**: Jiroskop ve ivmeölçer ile yönelim takibi.
- **DVL (Doppler Velocity Log)**: Su tabanına ses dalgaları göndererek yere göre gerçek hız ölçümü (GPS olmayan dünyada ana navigasyon).

## 🛡️ Güvenlik ve Güç Yönetimi
- **Kill-Switch**: Nem sensörleri sızıntı algıladığı anda ana batarya bağlantısını milisaniyeler içinde kesen acil durum mekanizması.
- **Akıllı Batarya**: Li-Po 4S-6S piller ve termal izleme.
- **Sinyal İzolasyonu**: Suyun RF sinyallerini emmesi nedeniyle GPS'siz navigasyon zorunluluğu.

---
*OpenAUV Engineering Standard - Electronics & Hardware Division*
