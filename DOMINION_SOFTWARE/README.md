# DOMINION: YAZILIM 💻

![Yazılım Banner](../_ASSETS/software_banner.png)

Aracın "akıllı" kısmı burada hayat bulur. Sualtı yazılımı, hata payının sıfır olduğu bir "Gerçek Zamanlı" (Real-Time) mimaridir.

## 🕸️ 1. ROS 2 (Robot İşletim Sistemi) Mimarisi
Aracın sinir sistemi modüler Node (Düğüm) yapısı üzerine kuruludur:
- **Modülerlik**: Görüntü işleme, motor sürücü ve sensör okuma düğümleri bağımsız çalışır.
- **Hata İzolasyonu**: Bir düğüm çöktüğünde sistemin geri kalanı aracı güvenli moda alabilir.

## 🧭 2. Sensör Füzyonu ve Navigasyon
GPS sinyallerinin santimetreler içinde yok olduğu bir dünyada konumlanma:
- **Kalman Filtresi**: DVL, IMU ve Barometre verilerini birleştirerek gürültülü verileri temizler ve en yakın doğru konumu tahmin eder.
- **Ölü Hesaplama (Dead Reckoning)**: Sadece iç sensörlere güvenerek hatasız "ölü hesaplama" algoritmaları.

## 🧠 3. Durum Makinesi (Mission Planner)
Hiyerarşik karar mekanizması:
- **STANDBY**: Sızıntı ve batarya kontrolleri.
- **DALIS (DIVING)**: Hedef derinliğe dinamik kalibrasyonlu iniş.
- **WAYPOINT_NAV**: Akıntıya rağmen rota takibi.
- **OBJECT_DETECTION**: YOLO ile otonom nesne tanıma (Kapılar, işaretçiler).

---
*OpenAUV Mühendislik Standartları - Yazılım ve YZ Bölümü*
