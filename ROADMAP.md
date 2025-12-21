# 🎯 OpenAUV Stratejik Yol Haritası 2025

OpenAUV, sadece bir su altı aracı değil; suyun altındaki varlığımızı otonom bir mühendislik disiplinine dönüştürme vizyonudur. Aşağıda, 2025 yılına kadar olan stratejik gelişim yolculuğumuz yer almaktadır.

---

## 🔱 Vizyoner Hedefler (Visionary Goals)

### 1. Dijital İkiz ve Hiper-Simülasyon
Gelecekte, ilk somunu sıkmadan önce aracın her türlü akıntı, basınç ve görsel engel altında %100 doğrulukla simüle edilmesini hedefliyoruz.
- [ ] Isaac Sim / Gazebo entegrasyonu derinleştirilecek.
- [ ] CFD verileri doğrudan simülasyon ortamına aktarılacak.

### 2. Otonom Sürü (Swarm) Teknolojileri
Birden fazla AUV'nin koordineli bir şekilde geniş alan taraması yapabilmesi.
- [ ] Multi-agent iletişim protokolleri eklenecek.
- [ ] Sürü bazlı görev planlama algoritmaları.

### 3. Akıllı Servis ve Kurtarma (SAR)
AUV'lerin sadece gözlem yapması değil, nesne taşıma ve kurtarma görevlerinde aktif rol alması.
- [ ] 7-DoF robot kol entegrasyonu.
- [ ] Yapay zeka destekli otonom nesne yakalama.

---

## 📅 Roadmap Zaman Çizelgesi

### FAZ 1: Altyapı ve Temel (Tamamlandı)
- ✅ Dominion mimarisi kurulumu.
- ✅ ROS 2 temel paket yapılandırması.
- ✅ Teknik manifestonun yayınlanması.

### 🟢 Phase 2: Core Logic (Aktif)
- [x] **PID Kontrolcü**: Derinlik ve yön koruma için yüksek hassasiyetli PID sınıfları.
- [x] **Görev Durum Makinesi**: STANDBY, DIVING, MISSION ve EMERGENCY durum yönetimi.
- [x] **Sensör Entegrasyonu**: Basınç verisiyle gerçek zamanlı derinlik tahmini (LPL Filtreli).
- [x] **Hata Yönetimi (Fail-Safe)**: Sızıntı ve düşük batarya durumunda otomatik yüzeye çıkma protokolleri.

### FAZ 3: Otonomi ve Algı (Aktif)
- [x] **YOLOv11 Entegrasyonu**: Sualtı nesne tanıma (Simüle edilmiş Jetson Orin motoru).
- [x] **Gelişmiş Odometri**: IMU ve Basınç verisiyle gerçek zamanlı otonom konum takibi.
- [x] **Engel Sakınma**: Görsel verilere dayalı reaktif engel sakınma protokolü.
- [ ] **3D SLAM**: Stereo Kamera & Sonar ile haritalama.

---

## 🛠️ Katkıda Bulunma Vizyonu
OpenAUV, bireysel kahramanlar yerine kolektif bir mühendislik aklına inanır. Eğer sende bu "Mavi Vatan" vizyonunun bir parçası olmak istiyorsan, [CONTRIBUTING.md](CONTRIBUTING.md) dosyamızı incele.

> **"Deri̇nli̇kler seni̇ korkutmasın, aksine veri̇leri̇ni̇zi̇n doğruluğuyla o sessi̇zli̇ği̇ anlamlı kılın."**

---
<div align="center">
  <img src="https://img.shields.io/badge/Stratejik-Yol_Haritasi-black?style=for-the-badge&logo=target" alt="Roadmap">
</div>
