# DOMINION: MEKANİK 🏗️

![Mekanik Banner](../_ASSETS/mechanical_banner.png)

Sualtı dünyasında tasarım sadece görünüş değildir, doğrudan fiziksel hayatta kalma meselesidir. Mekanik Dominion, OpenAUV'nin fiziksel formunu ve direncini temsil eder.

## 🌊 1. Gövde Tasarımı (Pressure Hull)
Basınçlı kap tasarımı, en derin noktalarda bile içerideki hassas elektronikleri korumalıdır:
- **Ansys Fluent (CFD)**: Akışkanlar dinamiği analizleri ile sürüklenme kuvvetlerinin (Drag) minimize edilmesi.
- **Malzeme Seçimi**: Alüminyum 6000 serisi (hafif ve dayanıklı), Akrilik (görsel denetim sağlar) ve Polikarbonat.

## 🛡️ 2. Sızdırmazlık Teknikleri
Su sızıntısı; bir olasılık değil, yönetilmesi gereken bir risktir:
- **O-Ring Kanalları**: Radyal ve aksiyel sızdırmazlık hesaplamaları ile çift katmanlı koruma.
- **WTE (Su Geçirmez Hazne)**: Kablo geçiş rakorları ve epoksi döküm teknikleri (Potting).

## ⚖️ 3. Statik Denge ve Batmazlık
Aracın su altında dengeli durması, yazılımın yükünü %50 azaltır:
- **Yüzme Merkezi (CB) vs Ağırlık Merkezi (CG)**: Pozitif stabilite için CB noktasının CG'den yukarıda olması şarttır.
- **Nötr Batmazlık**: Aracın su altında askıda kalabilmesi için ağırlık-hacim optimizasyonu.

## 🚀 4. İtki Sistemi (Thruster Configuration)
- **Serbestlik Derecesi (DoF)**: 4, 6 veya 8 motorlu vektörel dizilimler.
- **Vektörel Dizilim**: Yatay ve dikey yönde maksimum manevra kabiliyeti.

---
*OpenAUV Mühendislik Standartları - Mekanik Tasarım Bölümü*
