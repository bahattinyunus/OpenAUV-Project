<div align="center">

![OpenAUV Hero Banner](_ASSETS/hero_banner.png)

# 🌊 OpenAUV: Derinliklerin Mimarları
### *Otonom Sualtı Robotik Sistemleri İçin Gelişmiş Mühendislik Ekosistemi*

[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-E91E63.svg?style=for-the-badge&logo=mit-license&logoColor=white)](https://opensource.org/licenses/MIT)
[![ROS2](https://img.shields.io/badge/ROS2-Foxy/Humble-2196F3.svg?style=for-the-badge&logo=ros&logoColor=white)](https://www.ros.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-4CAF50.svg?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Status](https://img.shields.io/badge/Durum-Aktif_Operasyon-FF9800.svg?style=for-the-badge&logo=statuspage&logoColor=white)](https://github.com/bahattinyunus/auv)

---

**OpenAUV**, sualtının acımasız ve öngörülemez dünyasında tam otonom egemenlik kurmak için tasarlanmış yüksek performanslı bir mühendislik dökümantasyon ve yazılım merkezidir. Bu proje, bir araçtan daha fazlası; derinlikleri anlamanın ve yönetmenin dijital anahtarıdır.

> [!IMPORTANT]
> **OPERASYONEL MANTRA:** Sualtı robotiğinde hata payı yoktur. Mikron düzeyinde sızdırmazlık, milisaniye düzeyinde otonom karar ve tam fiziksel kararlılık... OpenAUV, kağıt üzerindeki ilk çizgiden operasyonel mükemmelliğe giden meşakkatli yolu profesyonelleştirir.

[⚓ Dökümantasyon](#-komuta-merkezi-command-center) • [Katkıda Bulunma](CONTRIBUTING.md) • [Vizyon](#-vi̇zyon--manifi̇esto) • [Strateji](ROADMAP.md) • [Standartlar](EXCELLENCE.md)

---

### 🛠️ Teknolojik Altyapı (Fast-Stack)
`C++ / ROS 2` • `Python / PyTorch` • `OpenCV / YOLOv11` • `NVIDIA CUDA` • `SolidWorks` • `Ansys Fluent`

</div>

<br>

## 🌌 Vi̇zyon & Mani̇festo

Sualtı dünyası, kara robotiğindeki geleneksel hatalardan çok daha acımasız bir geri bildirime sahiptir. Burada fizik kuralları pazarlık kabul etmez. Bizim vizyonumuz, bu karanlık ve yüksek basınçlı ortamda "yalnız kurtlara" dönüşen AUV'leri, en sarsılmaz mühendislik temelleri üzerinde inşa etmektir.

*   **🔱 Hidrosferde Var Olma Mücadelesi:** Sadece su geçirmeyen bir tüp değil, akışkanla uyum içinde dans eden hidrodinamik bir form.
*   **🧩 Dijital İkiz Paradigması:** Gerçek dünyada tek bir vida sıkılmadan önce, dijital evrende binlerce saatlik operasyon tecrübesi.
*   **🧠 Otonom Egemenlik:** Dış müdahaleden bağımsız, veriyi kaynağında işleyip kritik kararlar verebilen yapay zeka aklı.

---

## 🏗️ Mühendi̇sli̇k Analizi (The Core Pillars)

OpenAUV'nin mimari DNA'sı üç sarsılmaz sütun üzerine kurulmuştur:

> [!TIP]
> **Hassasiyet (Precision):** Mekanik sızdırmazlıkta mikron düzeyinde toleranslar ve CNC hassasiyetinde üretim disiplini.
> 
> **Yedeklilik (Redundancy):** Kritik sistemlerde (İşlemci, Güç, Haberleşme) yedekli mimari ile en zorlu arıza anında bile hayatta kalma ve eve dönüş garantisi.
> 
> **Otonomi (Autonomy):** ROS 2 tabanlı, ileri seviye sensör füzyonu ve düşük gecikmeli karar mekanizması.

---

## 🛡️ Donanım Ekosi̇stemi̇ (Hardware Ecosystem)

<table align="center">
  <thead>
    <tr>
      <th>Bileşen</th>
      <th>Tercih Edilen Teknoloji</th>
      <th>Stratejik Fonksiyon</th>
      <th>Mühendislik Tercihi (Rationale)</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>🧠 Ana İşlemci</strong></td>
      <td>NVIDIA Jetson Orin</td>
      <td>Yapay Zeka & Algı</td>
      <td>Gerçek zamanlı YOLOv11 ve 3D SLAM için GPU hızlandırmalı performans.</td>
    </tr>
    <tr>
      <td><strong>🧭 Kontrol Birimi</strong></td>
      <td>Pixhawk 6C</td>
      <td>Alt Seviye Kontrol</td>
      <td>EKF3 (Genişletilmiş Kalman Filtresi) ve sarsılmaz PID kararlılığı.</td>
    </tr>
    <tr>
      <td><strong>🚀 İticiler</strong></td>
      <td>BlueRobotics T200</td>
      <td>Vektörel İtki</td>
      <td>Yüksek verimlilik, sualtı dayanıklılığı ve kanıtlanmış güvenilirlik.</td>
    </tr>
    <tr>
      <td><strong>📸 Görsel Algı</strong></td>
      <td>Stereo/Sonar Kamera</td>
      <td>3D Derinlik</td>
      <td>Sualtındaki optik bozulmaları minimalize eden derinlik tayini.</td>
    </tr>
    <tr>
      <td><strong>📡 Konumlandırma</strong></td>
      <td>DVL + IMU + Baro</td>
      <td>Lokalizasyon</td>
      <td>GPS'siz derinliklerde santimetrik doğrulukla "Dead Reckoning".</td>
    </tr>
  </tbody>
</table>

---

## OpenAUV: OTONOM SUALTI ARACI EKOSİSTEMİ 🔱

![Hero Banner](_ASSETS/hero_banner.png)

[![ROS 2](https://img.shields.io/badge/ROS2-Humble%20%7C%20Iron-blue?style=for-the-badge&logo=ros)](https://docs.ros.org/)
[![NVIDIA Jetson](https://img.shields.io/badge/AI-NVIDIA%20Jetson%20Orin-green?style=for-the-badge&logo=nvidia)](https://www.nvidia.com/en-us/autonomous-machines/embedded-systems/)
[![Mavi Vatan](https://img.shields.io/badge/Mission-Mavi%20Vatan-0984e3?style=for-the-badge)](https://github.com/bahattinyunus/auv)
[![License](https://img.shields.io/badge/License-MIT-gold?style=for-the-badge)](LICENSE)

OpenAUV, yeni nesil sualtı otonom sistemleri için geliştirilmiş, yüksek performanslı ve modüler bir mühendislik platformudur. "Mavi Vatan" vizyonuyla, derinliklerin keşfi ve savunması için gereken tüm disiplinleri (Mekanik, Elektronik, Yazılım) tek bir çatı altında birleştirir.

## 🎮 COMMAND CENTER: SİSTEM DOMINIONLARI

Dünya standartlarında bir AUV projesi, kusursuz bir entegrasyon gerektirir:

| Dominion | Odak Alanı | Temantik |
| :--- | :--- | :--- |
| [**🏗️ MEKANİK**](DOMINION_MECHANICAL) | Basınç Haznesi, CFD, Statik Stabilite | [İncele](DOMINION_MECHANICAL/README.md) |
| [**⚡ ELEKTRONİK**](DOMINION_ELECTRONICS) | Güç Dağıtımı, Aviyonik, Sensör Füzyon | [İncele](DOMINION_ELECTRONICS/README.md) |
| [**🧠 YAZILIM**](DOMINION_SOFTWARE) | ROS 2 Core, Otonomi, YOLO Perception | [İncele](DOMINION_SOFTWARE/README.md) |
| [**🚩 GÖREV**](DOMINION_MISSION) | Taktiksel Planlama, Operasyonel Saha | [İncele](DOMINION_MISSION/README.md) |

---

## 🚀 ÖNE ÇIKAN TEKNOLOJİK YETENEKLER

- **[Yüksek Hiyerarşili Otonomi](DOMINION_SOFTWARE/src/mission_planner.py)**: Taktiksel hedefleri (Kapı geçişi, hat takibi) otomatik olarak sekanslayan akıllı görev planlayıcı.
- **[Reaktif Engel Sakınma](DOMINION_SOFTWARE/src/obstacle_avoidance.py)**: YOLOv11 verileriyle milisaniyeler içinde dinamik rota düzeltme yeteneği.
- **[Hidrostatik Mükemmeliyet](EXCELLENCE.md)**: ±0.1m hassasiyetle derinlik tutma (PID) ve pasif kararlı mekanik dizayn.
- **[Fail-Safe Alpha](DOMINION_SOFTWARE/src/auv_core_node.py)**: Sızıntı ve düşük enerji durumlarında tetiklenen "Güvenli Yüzeye Çıkış" protokolleri.

## 🛠️ GELİŞTİRİCİ BAŞLANGIÇ REHBERİ

### Gereksinimler
- Ubuntu 22.04 LTS
- ROS 2 Humble / Iron
- Python 3.10+ & OpenCV

### Kurulum ve Çalıştırma
```bash
# Repo'yu klonlayın
git clone https://github.com/bahattinyunus/auv.git

# Bağımlılıkları yükleyin
rosdep install --from-paths src --ignore-src -r -y

# Sistemi ateşleyin (Launch)
ros2 launch openauv auv_launch.py
```

## 🗺️ STRATEJİK YOL HARİTASI
Projenin gelişim evrelerini ve gelecek vizyonunu [**ROADMAP.md**](ROADMAP.md) üzerinden takip edebilirsiniz.

---
*Gelecek Derinliklerde, Vizyonumuz Arşta.* [**Mühendislik Standartları (EXCELLENCE.md)**](EXCELLENCE.md)

## 🛰️ Tactical Architecture (Sistem Mimarisi)

Aşağıdaki diyagram, OpenAUV'nin donanım ve yazılım katmanları arasındaki otonom senkronizasyonu ve veri akışını temsil eder:

```mermaid
graph TD
    subgraph "Sensing Layer (Algılama)"
        IMU["BNO055 IMU"] --> KF["Kalman Filtresi"]
        PRS["Barometre (30 Bar)"] --> KF
        DVL["DVL Sonar Scan"] --> KF
    end

    subgraph "The Brain-Core (ROS 2 / AI)"
        KF --> SLAM["EKF-SLAM Map"]
        CAM["Dual Stereo Vision"] --> YOLO["YOLOv11 Target Detect"]
        YOLO --> SM["State Machine Control"]
        SLAM --> SM
    end

    subgraph "Action Layer (Eylem)"
        SM --> PID["Precise PID Control"]
        PID --> THR["Vectored Thruster Matrix"]
        SM --> ACT["Scientific Payload / Grabber"]
    end

    style SM fill:#102233,stroke:#0984e3,stroke-width:3px,color:#fff
    style YOLO fill:#102233,stroke:#00cec9,stroke-width:3px,color:#fff
    style THR fill:#102233,stroke:#d63031,stroke-width:3px,color:#fff
    linkStyle default stroke:#636e72,stroke-width:1px
```

---

## 📊 Operasyonel Sistem Sağlığı (Simulated System Health)

<div align="center">

| Alt Sistem | Durum | Yük | Kritik Seviye |
| :--- | :---: | :---: | :---: |
| **Gövde/Basınç** | `⚓ GÜVENLİ` | 1.2 Bar | [][][][][][][][][][] %12 |
| **Enerji/Batarya** | `⚡ AKTİF` | 16.4V | [###########---] %85 |
| **İşlemci (Jetson)** | `🧠 NOMİNAL` | 34% | [####----------] %34 |
| **Sızdırmazlık** | `�️ TAM` | 0% Nem | [--------------] %0 |

</div>

---

## 🔬 Mühendi̇sli̇k Standartları & Protokoller

OpenAUV, akademik disiplin ve saha tecrübesinin birleşimidir. Tüm operasyonlarımız şu temel dökümanlar ışığında yürütülür:

- **[💎 Mükemmeliyet Manifestosu (EXCELLENCE.md)](EXCELLENCE.md)**: Mühendislik kalite standartlarımız ve tasarım felsefemiz.
- **[🧪 Sızdırmazlık Testi Protokolü (_PROTOCOLS)](_PROTOCOLS/SIZDIRMAZLIK_TESTI.md)**: Dalış öncesi kritik basınç ve sızdırmazlık kontrol prosedürleri.
- **[📡 Sensör Kalibrasyon Rehberi](#)**: (Hazırlanıyor) IMU ve Pusula için saha kalibrasyon adımları.

---

## 🗺️ Gelişim Zaman Çizelgesi (Strategic Roadmap)

```mermaid
timeline
    title OpenAUV Evolution Journey
    2024 Final : Temeller Atıldı : Dominion Mimarisi Kuruldu : Teknik Manifesto Yayınlandı
    2025 Q1 : Sensör Füzyonu : ROS 2 Core Optimizasyonu : EKF Navigasyon Testleri
    2025 Q2 : Yapay Zeka Devrimi : YOLOv11 ile Otonom Nesne Tanıma : Dijital İkiz Simülasyonu
    2025 Q3 : Derin Deniz Operasyonları : 300 Metre Basınç Testi : Sürü (Swarm) İletişimi
```

---

## 🛠️ Hızlı Dağıtım (Quick Deployment)

OpenAUV ekosistemini dakikalar içinde hazır hale getirin:

```bash
# 1. Mühendislik kalesini klonlayın
git clone https://github.com/bahattinyunus/auv.git

# 2. Bağımlılık matrisini yükleyin
rosdep install --from-paths . --ignore-src -r -y

# 3. Colcon ile çekirdeği inşa edin
colcon build --symlink-install

# 4. Operasyonel çevreyi yükleyin
source install/setup.bash
```

---

## 📖 Teknik Kütüphane & SSS

<details>
<summary>⚓ Kritik Sualtı Robotik Terimleri (Genişletmek için tıklayın)</summary>

- **WTE (Watertight Enclosure):** Elektronik kalbin suyla temasını kesen, basınç dayanımlı hücre.
- **Nötr Batmazlık (Neutral Buoyancy):** Aracın su içinde ne battığı ne çıktığı, askıda kaldığı mükemmel mühendislik dengesi.
- **Dead Reckoning:** Dış referans olmadan, sadece ivmelenme ve hız verileriyle yapılan kör uçuş navigasyonu.
- **Cavitation:** İticilerde oluşan ve verimi düşüren mikro hava kabarcıkları.
</details>

<details>
<summary>❓ Sıkça Sorulan Sorular</summary>

**S: Neden C++ yerine yoğunlukla Python kullanılıyor?**  
C: ROS 2 katmanında hızlı prototipleme ve yüksek seviyeli AI algoritmaları için Python; düşük seviyeli kritik kontrol döngüleri için ise C++ hibrit yapısını kullanıyoruz.

**S: Sızdırmazlık güvenliğini nasıl sağlıyorsunuz?**  
C: Basınç altında kendini mühürleyen çift katmanlı O-Ring dizilimi ve hazne içi vakum testi ile.
</details>

---

<div align="center">
  <h3>🌊 Deri̇nli̇kler Seni̇ Çağırıyor...</h3>
  <sub>Sualtı Robotiğinin Geleceği İçin, Tutku ve Egemenlik Odaklı İnşa Edildi.</sub>
  <br>
  <sub>Mühendislik Standartlarımız: [EXCELLENCE.md](EXCELLENCE.md)</sub>
  <br><br>
  <img src="https://img.shields.io/badge/OpenAUV-Command_Center-2196F3?style=for-the-badge&logo=anchor&logoColor=white" alt="Footer">
</div>

---

<div align="center">
  <sub>Tüm hakları OpenAUV Topluluğuna aittir. Operasyonel mükemmellik her mühendisin hakkıdır.</sub>
  <br>
  <sub>Mavi Vatan'da ❤️ ile tasarlandı.</sub>
</div>
