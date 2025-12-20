# 🧪 Sızdırmazlık ve Basınç Testi Protokolü (WTE Test Script)

Bu protokol, OpenAUV'nin su geçirmez haznelerinin (Watertight Enclosures) derin deniz operasyonları öncesindeki test sürecini tanımlar.

---

## 🛠️ Hazırlık
- **Vakum Pompası**: Hazne içindeki havayı tahliye etmek için.
- **Vakum Ölçer (Manometre)**: Basınç değişimini izlemek için.
- **O-Ring Yağı**: Silikon tabanlı, yüksek kaliteli yağ.
- **Temizlik**: Kanallarda saç teli veya toz zerresi olmadığından emin olun (Sızıntıların %90'ı bunlardan kaynaklanır).

---

## 📉 Test Adımları

### 1. Vakum Testi (Kuru Test)
1. Hazneyi boş bir şekilde kapatın.
2. Vakum pompası ile hazne içindeki havayı **-5 PSI** seviyesine kadar tahliye edin.
3. **15 dakika** bekleyin.
4. Manometredeki değerde **0.1 PSI**'dan fazla sapma varsa, testi durdurun ve O-Ringler ile kablo rakorlarını (penetrators) kontrol edin.

### 2. Daldırma Testi (Basınçsız)
1. Hazneyi tam sızdırmazlık sağlandıktan sonra bir tatlı su havuzuna daldırın.
2. Kablo girişlerinden veya kapak birleşim yerlerinden "hava kabarcığı" gelip gelmediğini gözlemleyin.
3. Aracı **30 dakika** su altında bırakın.

### 3. Hiperbarik Test (Opsiyonel / İleri Seviye)
1. Aracı bir basınç tankına yerleştirin.
2. Hedef operasyon derinliğinin (örneğin 100m = 10 Bar) **1.2 katı** kadar basınç uygulayın.

---

## 🚨 Sızıntı Tespit Edilirse
- O-Ring'i çıkarın ve üzerindeki yağı temizleyip mikroskop/büyüteç altında çizik kontrolü yapın.
- Akrilik borunun uç kısımlarındaki çapakları ve pürüzleri giderin.
- Kablo rakorlarının (penetrators) içindeki epoksi dolgunun çatlaklarını kontrol edin.

---
<div align="center">
  <sub>OpenAUV Mühendislik Protokolü - Rev 01</sub>
</div>
