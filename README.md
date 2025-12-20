<div align="center">

![OpenAUV Hero Banner](_ASSETS/hero_banner.png)

# 🌊 OpenAUV Projesi
### *Otonom Sualtı Araçları İçin Nihai Açık Kaynak Mühendislik Rehberi*

[![Lisans: MIT](https://img.shields.io/badge/Lisans-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![ROS2](https://img.shields.io/badge/ROS2-Foxy/Humble-blue)](https://www.ros.org/)
[![Python](https://img.shields.io/badge/Python-3.10+-brightgreen)](https://www.python.org/)
[![Mühendislik](https://img.shields.io/badge/Durum-Geli%C5%9Ftirme-orange)](https://github.com/bahattinyunus/auv)

---

**OpenAUV-Project**, sıfırdan bir Otonom Sualtı Aracı (AUV) geliştirmek isteyen mühendislik takımları, hobi meraklıları ve TEKNOFEST gibi yarışmalara hazırlanan öğrenciler için hazırlanmış kapsamlı bir açık kaynaklı mühendislik rehberidir.

> [!IMPORTANT]
> **Deri̇nli̇klere Mühendi̇sli̇k İmzası:** Sualtı robotiği; mekanik, sızdırmazlık, elektronik ve yapay zeka gibi birçok disiplinin mikron düzeyindeki hassasiyetle dansıdır. Bu rehber, kağıt üzerindeki ilk çizgiden otonom görev algoritmasına kadar uzanan meşakkatli ama öğretici bir yol haritası sunar.

[Dökümantasyon](#-komuta-merkezi) • [Katkıda Bulunma](CONTRIBUTING.md) • [Vizyon](#-vi̇zyon--manifi̇esto) • [GitHub](https://github.com/bahattinyunus/auv)

</div>

## 🌌 Vi̇zyon & Mani̇festo

Sualtı dünyası, kara robotiğindeki geleneksel hatalardan çok daha acımasız bir geri bildirime sahiptir. Burada hata payı mutlak sıfıra yakındır. Bizim vizyonumuz, bu acımasız ortamda "yalnız kurtlara" dönüşen AUV'leri, en sağlam mühendislik temelleri üzerinde inşa etmektir.

*   **Hidrosferde Var Olma Mücadelesi:** Sadece su geçirmeyen bir metal tüp değil, akışkanla mücadele eden hidrodinamik bir form.
*   **Dijital İkiz:** İlk alüminyum bloğu tornaya sokmadan önce, aracın dijital dünyada binlerce kez dalması.
*   **Otonom Egemenlik:** Dış müdahale olmadan, verileri derinliklerde işleyip karar verebilen bir mühendislik aklı.

---

## 🏗️ Mühendi̇sli̇k Analizi (Deep-Dive)

OpenAUV'nin tasarım felsefesi üç ana sütun üzerine inşa edilmiştir:

1.  **Hassasiyet (Precision):** Mekanik sızdırmazlıkta mikron düzeyinde toleranslar.
2.  **Yedeklilik (Redundancy):** Kritik sistemlerde (İşlemci, Güç) yedekli mimari ile hata anında hayatta kalma.
3.  **Otonomi (Autonomy):** ROS 2 tabanlı, sensör füzyonlu karar mekanizması.

---

## 🛡️ Donanım Ekosi̇stemi̇ (Hardware Ecosystem)

| Bileşen | Tercih | Fonksiyon | Neden? |
| :--- | :--- | :--- | :--- |
| **Ana İşlemci** | NVIDIA Jetson Orin | Yapay Zeka & Algı | Gerçek zamanlı YOLOv11 ve SLAM performansı. |
| **Alt Seviye Kontrolcü** | Pixhawk 6C | Alt Seviye Kontrol | EKF (Genişletilmiş Kalman Filtresi) ve kararlı PID döngüleri. |
| **İticiler** | BlueRobotics T200 | İtki Sistemi | Güvenilir itki ve sualtı dayanıklılığı. |
| **Görüntüleme** | Stereo Kamera | Derinlik Algılama | Sualtı mesafesi tayini ve nesne tanıma. |
| **Sensörler** | DVL + IMU + Barometre | Lokalizasyon | GPS'siz ortamda santimetrik konumlandırma. |

---

## 📑 Komuta Merkezi (Command Center)

Sualtı robotiği; mekanik, sızdırmazlık, elektronik, kontrol ve yapay zeka gibi birçok disiplini bir araya getirir. OpenAUV, bu karmaşık süreci "Dominion" mimarisi ile yönetilebilir parçalara ayırır.

<table align="center" width="100%">
  <tr>
    <td align="center" width="50%">
      <a href="DOMINION_MECHANICAL/README.md">
        <h3>🏗️ Mekanik</h3>
        <p>Gövde tasarımı, sızdırmazlık teknikleri ve itki sistemleri.</p>
      </a>
    </td>
    <td align="center" width="50%">
      <a href="DOMINION_ELECTRONICS/README.md">
        <h3>⚡ Elektronik</h3>
        <p>Sensör füzyonu, güç dağıtımı ve işlemci mimarisi.</p>
      </a>
    </td>
  </tr>
  <tr>
    <td align="center" width="50%">
      <a href="DOMINION_SOFTWARE/README.md">
        <h3>💻 Yazılım</h3>
        <p>ROS 2 entegrasyonu, SLAM ve AI destekli otonomi.</p>
      </a>
    </td>
    <td align="center" width="50%">
      <a href="DOMINION_MISSION/README.md">
        <h3>🏆 Görev</h3>
        <p>Yarışma stratejileri, görev planlama ve raporlama.</p>
      </a>
    </td>
  </tr>
</table>

---

## 🎯 Mi̇syon Beyanı (Mission Statement)
Geleceğin sualtı teknolojilerini demokratikleştirmek ve mühendislik topluluklarına sağlam bir temel sunmak. Bizim görevimiz, derinliklerdeki karmaşıklığı açık kaynaklı çözümlerle basitleştirmektir.

---

## 🛰️ Sistem Mi̇mari̇si̇ (Tactical Architecture)

Aşağıdaki diyagram, OpenAUV'nin donanım ve yazılım katmanları arasındaki otonom senkronizasyonu temsil eder:

```mermaid
graph TD
    subgraph "Algılama Katmanı (Sensing)"
        IMU[BNO055 IMU] --> KF[Kalman Filtresi]
        PRS[Basınç Sensörü] --> KF
        DVL[DVL Sonar] --> KF
    end

    subgraph "Otonom Beyin (ROS 2)"
        KF --> SLAM[Konumlandırma ve Haritalama]
        CAM[Görsel Algı] --> YOLO[YZ Nesne Tanıma]
        YOLO --> SM[Durum Makinesi / Görev Planlayıcı]
        SLAM --> SM
    end

    subgraph "Eylem Katmanı (Action)"
        SM --> PID[PID Kontrolcü]
        PID --> THR[İtici Matrisi]
        SM --> ACT[Eyleyiciler / Payload]
    end

    style SM fill:#2d3436,stroke:#0984e3,stroke-width:2px,color:#fff
    style YOLO fill:#2d3436,stroke:#00cec9,stroke-width:2px,color:#fff
    style THR fill:#2d3436,stroke:#d63031,stroke-width:2px,color:#fff
```

---

## 📊 Sistem Durum Matri̇si̇ (Status Matrix)

| Alt Sistem | Durum | Mühendislik Odağı | Teknoloji Yığını |
| :--- | :---: | :--- | :--- |
| **Mekanik** | `DAĞITILDI` | Hidrodinamik & Sızdırmazlık | Al-6061 / CNC |
| **Elektronik** | `KARARLI` | Güç & Gürültü İzolasyonu | Jetson / Pixhawk |
| **Yazılım** | `AKTİF` | ROS 2 / CV / Sensör Füzyonu | Python / C++ / ROS2 |
| **Görev** | `HAZIR` | Stratejik Manevralar | YZ Stratejisi |

---

## 🗺️ Strateji̇k Yol Hari̇tası (2025 Vizyonu)

```mermaid
timeline
    title OpenAUV Gelişim Yol Haritası
    2024 Ç4 : Repo Başlatıldı : Dominion Mimarisi : Altyapı Kurulumu
    2025 Ç1 : Teknik Manifesto : ROS 2 Çekirdek Entegrasyonu : Sensör Füzyonu
    2025 Ç2 : İleri SLAM : Dijital İkiz Simülasyonu : YZ Destekli Nesne Kurtarma
    2025 Ç3 : Çoklu Ajan Sürü Desteği : Derin Deniz Uzun Menzilli Görev : Küresel İşbirliği
```

---

## 🛠️ Kurulum ve Dağıtım (Quick Start)

OpenAUV çalışma alanını klonlayın ve ROS 2 ortamını hazırlayın:

```bash
# Repo'yu klonlayın
git clone https://github.com/bahattinyunus/auv.git

# Bağımlılıkları kontrol edin
rosdep install --from-paths . --ignore-src -r -y

# Colcon ile derleyin
colcon build --packages-select openauv

# Ortamı yükleyin
source install/setup.bash
```

---

## 📖 Tekni̇k Sözlük & SSS (Glossary & FAQ)

### Sualtı Robotik Terimleri
- **WTE (Watertight Enclosure):** Elektroniklerin bulunduğu su geçirmez hazne.
- **Negatif/Pozitif Batmazlık:** Aracın batma veya yüzme eğilimi. Bizim hedefimiz her zaman "Nötr Batmazlık" (Neutral Buoyancy).
- **Ölü Hesaplama (Dead Reckoning):** Sadece iç sensörlerle (IMU, DVL) yapılan konum tahmini.
- **Faydalı Yük (Payload):** Aracın taşıdığı görev odaklı ekstra donanımlar (Robot kol, sonar, kamera).

### Sıkça Sorulan Sorular
**S: Neden ROS 2 tercih edildi?**  
C: Modülerlik ve "Veri Dağıtım Servisi" (DDS) sayesinde farklı sensör düğümlerinin güvenilir bir şekilde haberleşmesi için.

**S: Araç ne kadar derine inebilir?**  
C: Standart tasarımımız 100 metre basınca dayanıklıdır. Özel modifikasyonlarla bu 300 metreye kadar çıkarılabilir.

---

<div align="center">
  <h3>🌊 Deri̇nli̇kler Seni̇ Çağırıyor...</h3>
  <sub>Sualtı Robotiğinin Geleceği İçin İnşa Edildi. Tutkuyla İnşa Edildi. Egemenlik İçin İnşa Edildi.</sub>
  <br>
  <sub>Mühendislik standartlarımız için [EXCELLENCE.md](EXCELLENCE.md) dosyasını inceleyin.</sub>
  <br><br>
  <img src="https://img.shields.io/badge/OpenAUV-Project-blue?style=for-the-badge&logo=anchor&logoColor=white" alt="Footer">
</div>

---

<div align="center">
  <sub>Tüm hakları OpenAUV topluluğuna aittir. Her türlü Issue, hata bildirimi ve katkı için kapımız açık.</sub>
  <br>
  <sub>Mavi Vatan'da ❤️ ile üretildi</sub>
</div>
