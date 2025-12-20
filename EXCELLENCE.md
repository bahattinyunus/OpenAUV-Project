# 💎 OpenAUV Excellence Manifesto

OpenAUV projesinde "iyi" yeterli değildir. Sualtı robotiğinin acımasız fizik kuralları altında, sadece "mükemmel" olan hayatta kalabilir. Bu döküman, projemizin mühendislik standartlarını ve kalite felsefesini tanımlar.

---

## 🏗️ 1. Mühendislik Standartları

### Hassasiyet (Precision)
- Tüm mekanik parçalar CNC veya hassas lazer kesim ile üretilmelidir.
- O-Ring kanalları, basınç altında sızdırmazlık sağlamak için mikron düzeyinde toleranslarla tasarlanmalıdır.

### Yedeklilik (Redundancy)
- Kritik sensörler (IMU, Barometre) en az iki adet bulunmalı veya sensör füzyonu ile hatalar minimize edilmelidir.
- Yazılımsal "Watchdog" mekanizmaları, herhangi bir kilitlenme durumunda aracı güvenli moda almalıdır.

### Modülerlik (Modularity)
- Her "Dominion" (Mekanik, Elektronik, Yazılım) birbirinden bağımsız test edilebilir olmalıdır.
- Kablolama, "spagetti" karmaşasından uzak, terminal blokları ve profesyonel konnektörler ile yönetilmelidir.

---

## 🎨 2. Görsel ve Yapısal Disiplin

### Kod Kalitesi
- Tüm Python kodları **PEP 8**, C++ kodları ise **Google C++ Style Guide** ile uyumlu olmalıdır.
- Kodlar "kendi kendini açıklayan" (self-documenting) yapıda olmalı, karmaşık mantıklar mutlaka yorum satırları ile desteklenmelidir.

### Dökümantasyon Disiplini
- Her yeni özellik, dökümante edilmeden "tamamlanmış" sayılmaz.
- README dosyaları sadece "ne olduğunu" değil, "neden o şekilde yapıldığını" (rationale) anlatmalıdır.

---

## 🔱 3. Sualtı Egemenliği ve Etik

- **Açık Kaynak Ruhu**: Bilgi paylaştıkça çoğalır. Geliştirdiğimiz her algoritma, topluluğun bir adım ileri gitmesi içindir.
- **Sürdürülebilirlik**: Sualtı ekosistemine zarar vermeyen malzemeler ve düşük karbon ayak izli üretim süreçleri teşvik edilir.

> **"Kusursuzluk, eklenecek bir şey kalmadığında değil, çıkarılacak bir şey kalmadığında elde edilmiştir."**

---
<div align="center">
  <sub>OpenAUV Excellence Standard v1.0</sub>
</div>
