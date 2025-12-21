# DOMINION: ELEKTRONİK ⚡

![Elektronik Banner](../_ASSETS/electronics_banner.png)

 Aracın "sinir sistemi" ve ana yaşam destek ünitesi burasıdır. Sualtındaki yüksek EMI, basınç ve kısıtlı güç kaynakları altında %100 güvenilirlik hedeflenir.

## ⚡ 1. Güç ve Veri Dağıtım Mimarisi

```mermaid
graph LR
    subgraph "Güç Katmanı (Power)"
        LiPo["LiPo Batarya (14.8V - 22.2V)"] --> BMS["Akıllı BMS / Safety Cut-off"]
        BMS --> PDB["Power Distribution Board"]
        PDB --> ESC["6x/8x Motor Sürücüler (ESC)"]
    end

    subgraph "Veri & Kontrol (Logic)"
        PDB --> REG["Internal Regulators (5V/12V)"]
        REG --> JET["NVIDIA Jetson (AI & CV Core)"]
        REG --> FC["Flight Controller (Pixhawk/STM32)"]
        JET <--> FC["Serial/CAN/Ethernet"]
    end

    style LiPo fill:#d63031,stroke:#fff,color:#fff
    style JET fill:#102233,stroke:#00cec9,stroke-width:2px,color:#fff
    style FC fill:#102233,stroke:#0984e3,stroke-width:2px,color:#fff
```

## 🧠 2. Aviyonik ve Isıl Dönüşüm
Havasız bir alanda ısınan işlemciler en büyük düşmandır:
- **Alüminyum Blok Soğutma**: İşlemci ısısının gövdeye (Heat-sink) doğrudan aktarımı.
- **Galvanik İzolasyon**: Yüksek akımlı motor hatlarının sensör hatlarından fiziksel ayrımı.

## 📡 3. Sensör Füzyon Matrisi
Aracın "duyuları" her milisaniyede veri akışı sağlar:
- **Navigasyon**: DVL (Hız), IMU (Oryantasyon), Pusula.
- **Çevresel**: Su kaçağı sensörleri, Hazne içi sıcaklık/nem, Batarya voltaj/akım telemetry.

## 🛡️ 4. EMI ve Sinyal Bütünlüğü
Motorlardan gelen elektromanyetik gürültüyü engellemek için:
- **Ferrit Çekirdekler**: Tüm kritik veri hatlarında gürültü filtresi.
- **Twisted Pair**: Haberleşme kablolarında sinyal bütünlüğünü koruma.

## 📊 5. AVİYONİK SPESİFİKASYON MATRİSİ

| Bileşen | Detay | Protokol | Güvenlik |
| :--- | :--- | :--- | :--- |
| **Ana İşlemci** | NVIDIA Jetson Orin Nano | PCIe / USB 3.2 | Termal Throttling |
| **Kontrolcü** | STM32H7 / Pixhawk Blue | CAN Bus / UART | Galvanik İzole |
| **Navigasyon** | DVL + 9-DoF IMU | SPI / Ethernet | Redundant Data |
| **Güç Hattı** | 50A Peak PDB | Opto-isolated | Fuse Protection |

---
*OpenAUV Mühendislik Standartları - Elektronik Aviyonik Bölümü [EXCELLENCE.md](../EXCELLENCE.md)*
