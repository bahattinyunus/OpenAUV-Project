# DOMINION: MEKANİK 🏗️

![Mekanik Banner](../_ASSETS/mechanical_banner.png)

 Aracın sualtındaki fiziksel varlığı ve direnci burada şekillenir. "Form follows function" ilkesiyle, her milimetreküp hidrodinamik verimlilik için optimize edilmiştir.

## 📐 1. Mekanik Montaj Hiyerarşisi

```mermaid
graph TD
    subgraph "Ana Gövde (External)"
        HULL["Basınç Haznesi (Al 6061-T6)"] --> ENDP["Akrilik Dom / Kapaklar"]
        HULL --> FRM["Vektörel Şasi (HDPE/Carbon)"]
    end

    subgraph "İç Mimari (Internal)"
        FRM --> TRAY["Elektronik Kızak Sistemi"]
        TRAY --> BATT["Batarya Bölmesi (İzole)"]
    end

    subgraph "Tahrik & Kontrol"
        FRM --> THR["Vektörel İtici Matrisi (4x/6x/8x)"]
        FRM --> ARM["Robot Kol (7-DoF Payload)"]
    end

    style HULL fill:#2d3436,stroke:#0984e3,stroke-width:2px,color:#fff
    style ENDP fill:#2d3436,stroke:#00cec9,stroke-width:2px,color:#fff
    style THR fill:#2d3436,stroke:#d63031,stroke-width:2px,color:#fff
```

## 🌊 2. Hidrodinamik ve CFD (Akışkanlar Dinamiği)
Sualtı dünyasında her kavis, enerji tasarrufu ve stabilite demektir:
- **Sürüklenme Katsayısı (Cd)**: Hedeflenen Cd < 0.3 (Damlacık formu optimizasyonu).
- **Ansys Fluent Analizleri**: Kritik düğüm noktalarında türbülans yönetimi.
- **Vektörel İtki**: 45 derecelik açılarla konumlandırılmış motorlar sayesinde 6 eksende tam manevra kabiliyeti.

## 🛡️ 3. Sızdırmazlık ve Basınç Dayanımı
Su sızıntısı bir kaza değil, tasarım eksikliğidir:
- **O-Ring Teknolojisi**: Dinamik sızdırmazlık için çift katmanlı "Face Seal" ve "Radial Seal" kombinasyonu.
- **Materyal Mühendisliği**: Tuzlu su korozyonuna karşı Eloksallı Alüminyum ve Titanyum Grade 5 vidalar.

## ⚖️ 4. Stabilite Analizi (Metacentric Height)
Aracın pasif stabilitesi, yazılımın yükünü %60 oranında azaltır:
- **CB > CG**: Yüzme merkezi daima ağırlık merkezinin üzerindedir (Sarsılmaz denge).
- **Trimming**: Farklı tuzluluk oranlarına göre ayarlanabilir balans ağırlık yuvaları.

---
*OpenAUV Mühendislik Standartları - Mekanik Tasarım Bölümü [EXCELLENCE.md](../EXCELLENCE.md)*
