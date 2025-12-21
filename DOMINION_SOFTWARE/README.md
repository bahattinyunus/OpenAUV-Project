# DOMINION: YAZILIM 💻

![Yazılım Banner](../_ASSETS/software_banner.png)

 Aracın "akıllı" kısmı burada hayat bulur. Sualtı yazılımı, hata payının sıfır olduğu bir "Gerçek Zamanlı" (Real-Time) mimaridir.

## ⚙️ 1. Çekirdek Kontrol Mantığı (Core Logic)
- **[PID Controller](src/pid_controller.py)**: Anti-windup ve clamping özelliklerine sahip, yüksek hassasiyetli kontrol döngüsü.
- **[Sensor Utils](src/sensor_utils.py)**: Basınç gürültüsünü temizleyen Low-Pass Filter (LPF) ve birim dönüşüm araçları.
- **[Visual Perception](src/visual_perception.py)**: YOLOv11 tabanlı, otonom nesne tanıma ve sınıflandırma (Simülasyon).
- **[Sensor Fusion](src/sensor_fusion.py)**: IMU ve derinlik verilerini birleştirerek `nav_msgs/Odometry` yayınlayan navigasyon çekirdeği.
- **[Obstacle Avoidance](src/obstacle_avoidance.py)**: Tespit edilen engellere karşı reaktif manevra üreten otonom pilot asistanı.
- **Safety protocols**: [auv_core_node.py](src/auv_core_node.py) içerisinde entegre sızıntı ve kritik batarya seviyesi takibi.

## 🕸️ 2. ROS 2 (Robot İşletim Sistemi) Mimarisi
Aracın sinir sistemi modüler Node (Düğüm) yapısı üzerine kuruludur:
- **Modülerlik**: Görüntü işleme, motor sürücü ve sensör okuma düğümleri bağımsız çalışır.
- **Hata İzolasyonu**: Bir düğüm çöktüğünde sistemin geri kalanı aracı güvenli moda alabilir.

## 🧭 3. Sensör Füzyonu ve Navigasyon
GPS sinyallerinin santimetreler içinde yok olduğu bir dünyada konumlanma:
- **Kalman Filtresi**: DVL, IMU ve Barometre verilerini birleştirerek gürültülü verileri temizler ve en yakın doğru konumu tahmin eder.
- **Ölü Hesaplama (Dead Reckoning)**: Sadece iç sensörlere güvenerek hatasız "ölü hesaplama" algoritmaları.

---
*OpenAUV Mühendislik Standartları - Yazılım ve YZ Bölümü*
