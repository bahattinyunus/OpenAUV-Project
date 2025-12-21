# DOMINION: YAZILIM 💻

![Yazılım Banner](../_ASSETS/software_banner.png)

 Aracın "akıllı" katmanı ve karar mekanizması burasıdır. OpenAUV yazılım mimarisi, yüksek hiyerarşili otonomi ve reaktif güvenliği birleştiren bir ROS 2 ekosistemidir.

## 🕸️ 1. Yazılım ve Kontrol Mimarisi

```mermaid
graph TD
    subgraph "Yüksek Seviye (Strategy)"
        MPL["Mission Planner (Tactical Sequencer)"] --> CORE["AUV Core Node (Master Control)"]
    end

    subgraph "Algı Katmanı (Perception)"
        VIS["Visual Perception (YOLO Simulation)"] --> NAV["Navigator (Sensor Fusion)"]
        NAV --> CORE
    end

    subgraph "Kontrol & Eylem (Action)"
        CORE --> PID["PID Controller (Stability)"]
        PID --> THR["Actuator Matrix (Vertical/Yaw)"]
    end

    style CORE fill:#102233,stroke:#0984e3,stroke-width:3px,color:#fff
    style VIS fill:#102233,stroke:#00cec9,stroke-width:2px,color:#fff
    style THR fill:#102233,stroke:#d63031,stroke-width:2px,color:#fff
```

## ⚙️ 2. Çekirdek Kontrol ve Yazılım Bileşenleri
- **[AUV Core Node](src/auv_core_node.py)**: Tüm sistemin karar vericisi. Fail-safe yönetimi ve durum makinesini koordine eder.
- **[Mission Planner](src/mission_planner.py)**: Gherkin benzeri taktiksel görev dizileri (Searching, Aligning, Task-Execution).
- **[PID Controller](src/pid_controller.py)**: Su altındaki hidrostatik direnci ve akıntıyı kompanse eden hassas kontrol döngüsü.

## 🧭 3. Navigasyon ve Füzyon Protokolleri
GPS'in olmadığı bir dünyada, Dead Reckoning (Ölü Hesaplama) başarının anahtarıdır:
- **[Sensor Fusion](src/sensor_fusion.py)**: IMU ve Derinlik verilerini birleştirerek `nav_msgs/Odometry` formatında konum tahmini sağlar.
- **[Obstacle Avoidance](src/obstacle_avoidance.py)**: Reaktif engel sakınma algoritması ile engellere karşı `Visual Feedback` tabanlı kaçınma manevrası üretir.

---
*OpenAUV Mühendislik Standartları - Yazılım ve YZ Bölümü [EXCELLENCE.md](../EXCELLENCE.md)*
