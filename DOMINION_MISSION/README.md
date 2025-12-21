# DOMINION: GÖREV & OPERASYON 🏆

![Görev Banner](../_ASSETS/hero_banner.png)

Görev Dominion'u, teknik mükemmelliğin sahaya indiği, strateji ve operasyonel disiplinin yönetildiği "Savaş Odası"dır.

## 🚩 1. Operasyonel Görev Akışı

```mermaid
graph TD
    PRE["Pre-Dive Checklist"] --> DEP["Deployment (Suya Bırakma)"]
    DEP --> AUTO["Autonomous Mission Execution"]
    AUTO --> FAIL{"Safe-Mode Trigger?"}
    FAIL -- YES --> EMER["Emergency Surface"]
    FAIL -- NO --> REC["Recovery (Geri Alma)"]
    REC --> ANAL["Post-Mission Analysis"]

    style PRE fill:#102233,stroke:#00cec9,stroke-width:2px,color:#fff
    style AUTO fill:#102233,stroke:#0984e3,stroke-width:2px,color:#fff
    style EMER fill:#2d3436,stroke:#d63031,stroke-width:3px,color:#fff
```

## 📋 2. Dalış Öncesi Kritik Kontrol Listesi (Pre-Dive)
Başarılı bir dalış, karada başlar:
- [ ] **Sızdırmazlık**: Vakum testi ve O-Ring gözle kontrolü.
- [ ] **Enerji**: Batarya voltajı > 16V (4S) ve yedek güç sistemleri.
- [ ] **Haberleşme**: Tether (Eğer varsa) veya Akustik Modem el sıkışması.
- [ ] **Sensörler**: IMU kalibrasyonu ve Barometre sıfırlama (Lokal atmosfer basıncı).

## 🧭 3. Gövde ve Yük Stratejileri (Tactical)
Her operasyon farklı bir konfigürasyon gerektirir:
- **Mapping Mission**: Yüksek çözünürlüklü Sonar ve SLAM odaklı navigasyon.
- **Object Recovery**: Robot kol (Manipulator) ve hedef odaklı bilgisayarlı görü.
- **Pipeline Monitoring**: Sürekli hat takibi ve anomali tespiti.

## 📊 4. Operasyon Sonrası Analiz (Log Review)
- **Data Playback**: ROS 2 Bag dosyalarının incelenmesi.
- **Error Audit**: Görev sırasında oluşan uyarıların ve PID salınımlarının analizi.
- **Wear & Tear**: Mekanik yorgunluk ve su sızıntı izi denetimi.

---
*OpenAUV Mühendislik Standartları - Operasyonel Mükemmeliyet Bölümü [EXCELLENCE.md](../EXCELLENCE.md)*
