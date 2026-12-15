<div align="center">

# 🌍 Aplicație Web de Predicție a Calității Aerului

### Predicții PM2.5 pentru următoarele 24 de ore bazate pe Machine Learning

[![Demo live](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://air-quality-psl.streamlit.app/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.29.0-FF4B4B.svg)](https://streamlit.io/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.3.2-orange.svg)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

[🚀 Demo live](https://air-quality-psl.streamlit.app/) •
[Despre](#-despre-proiect) •
[Funcționalități](#-funcționalități) •
[Instalare](#-instalare) •
[Utilizare](#-utilizare) •
[Documentație](#-documentație) •
[Echipa](#-echipa)

</div>

---

## 🚀 Demo live

**👉 [air-quality-psl.streamlit.app](https://air-quality-psl.streamlit.app/)**

Aplicația rulează online, fără instalare: apăsați „🚀 Generează Predicție” pentru predicția PM2.5 pe următoarele 24 de ore, pe baza datelor reale de calitate a aerului și a prognozei meteo.

> ℹ️ Dacă aplicația nu a fost folosită de câteva zile, Streamlit o pune în pauză. Apăsați „Yes, get this app back up!” și porniți-o din nou în aproximativ un minut. Prima predicție poate dura ~1 minut (descărcare date + antrenare model).

---

## 🇬🇧 In English

Web app that forecasts **PM2.5 air pollution for the next 24 hours** for any city. It pulls real hourly air-quality data (Copernicus CAMS via Open-Meteo) and real weather forecasts, trains a **Random Forest** regressor on ~90 days of history, and shows the forecast in an interactive Streamlit dashboard.

- **Data pipeline:** Open-Meteo Air Quality, Weather and Geocoding APIs (no API keys needed), with an offline fallback
- **Model:** Random Forest on 9 weather and time features plus 2 features from past PM2.5 values (same hour yesterday, previous-day average), all known at prediction time, evaluated with a **chronological train/test split** (no shuffling of time-series data) and compared against simple baselines (training mean, 24-hour persistence); it beats both, with test RMSE 15.49 vs 16.24 µg/m³ for 24-hour persistence
- **Engineering:** pytest test suite, GitHub Actions CI on Python 3.10–3.12, CodeQL, Docker
- **Team project** of three students: data collection (Antonio Berciu), ML model, testing & docs (Radu Munteanu), dashboard (Silviu Roman); see [Team](#-echipa)

---

## 📋 Despre Proiect

Aplicație web interactivă pentru **predicția nivelului PM2.5** (particule fine în aer) în următoarele 24 de ore, utilizând algoritmi de machine learning și date reale de la Open-Meteo Air Quality API (Copernicus CAMS) și Open-Meteo Weather API.

### 🎯 Scop

Să ofere informații precise despre calitatea aerului pentru a ajuta cetățenii să ia decizii informate despre activitățile lor zilnice și să își protejeze sănătatea.

### 🔬 Metodologie

- **Colectare Date**: Date PM2.5 reale din Open-Meteo Air Quality API (Copernicus CAMS) și date meteo reale din Open-Meteo
- **Model ML**: Random Forest Regressor cu 11 features (meteo, timp și PM2.5 din ziua anterioară)
- **Predicție**: Forecast pentru următoarele 24 de ore
- **Vizualizare**: Dashboard interactiv Streamlit cu grafice Plotly

---

## ✨ Funcționalități

### 📊 Dashboard Interactiv
- ✅ Predicții PM2.5 pentru următoarele 24 de ore
- ✅ Vizualizare date în timp real cu grafice interactive
- ✅ Categorii calitate aer conform standardului EPA
- ✅ Indicatori meteo curenti (temperatură, umiditate, vânt)
- ✅ Analiză date istorice și statistici

### 🤖 Model Machine Learning
- ✅ Random Forest Regressor antrenat pe date orare reale
- ✅ Evaluare model (RMSE, MAE, R²) cu împărțire cronologică train/test
- ✅ Comparație cu baseline-uri simple (media din antrenare, persistență 24h)
- ✅ Feature importance analysis
- ✅ Predicții bazate pe prognoza meteo reală

### 📈 Analiză și Raportare
- ✅ Corelație PM2.5 cu factori meteo
- ✅ Matrici de corelație
- ✅ Distribuții și histograme
- ✅ Export date și predicții

---

## 🛠️ Tehnologii

<div align="center">

| Categorie | Tehnologii |
|-----------|-----------|
| **Backend** | Python 3.10+, pandas, NumPy |
| **Machine Learning** | scikit-learn, Random Forest |
| **Frontend** | Streamlit, Plotly |
| **APIs** | Open-Meteo Air Quality (CAMS), Open-Meteo Weather, Open-Meteo Geocoding |
| **Testing** | pytest |
| **Version Control** | Git, GitHub |

</div>


## 🚀 Instalare

### Cerințe Sistem

- Python 3.10 sau mai recent
- pip (Python package manager)
- Git

### Pași de Instalare

#### 1️⃣ Clonare Repository

```bash
git clone https://github.com/radustst/Proiect_Calitate_Aer.git
cd Proiect_Calitate_Aer
```

#### 2️⃣ Creare Environment Virtual

**Windows:**
```powershell
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
python3 -m venv venv
source venv/bin/activate
```

#### 3️⃣ Instalare Dependențe

```bash
pip install -r requirements.txt
```

#### 4️⃣ Configurare Variabile de Mediu

```bash
# Windows
copy .env.example .env

# Linux/Mac
cp .env.example .env
```

> 🔑 **Nu este necesară nicio cheie API.** Toate datele vin de la [Open-Meteo](https://open-meteo.com/), gratuit. Fișierul `.env` este opțional și permite schimbarea orașului implicit.

## 💻 Utilizare

### Quick Start

Pentru a rula rapid aplicația:

```bash
# 1. Activează environment-ul virtual
venv\Scripts\activate  # Windows
source venv/bin/activate  # Linux/Mac

# 2. Rulează aplicația
streamlit run src/app.py
```

🌐 Aplicația va fi disponibilă la **`http://localhost:8501`**

### Workflow Complet

#### 1️⃣ Colectare Date de Antrenare

```bash
python src/data_collection.py
```

Această comandă:
- Colectează date PM2.5 reale din Open-Meteo Air Quality API (ultimele 90 zile)
- Adaugă datele meteo reale din aceleași ore (Open-Meteo)
- Salvează dataset-ul în `data/training_data.csv`

#### 2️⃣ Antrenare Model

```bash
python src/model.py
```

Această comandă:
- Încarcă dataset-ul de antrenare
- Antrenează modelul Random Forest
- Evaluează performanța (RMSE, MAE, R²)
- Salvează modelul în `models/pm25_model.joblib`

#### 3️⃣ Rulare Dashboard

```bash
streamlit run src/app.py
```

Dashboard-ul oferă:
- 🔮 **Predicții**: Generează predicții pentru 24h
- 📈 **Date Istorice**: Vizualizează datele colectate
- 📊 **Analiză**: Corelații și statistici
- ℹ️ **Despre**: Informații despre proiect

### 🧪 Rulare Teste

```bash
# Rulează toate testele
pytest tests/ -v

# Rulează teste specifice
pytest tests/test_model.py -v

# Cu coverage
pytest tests/ --cov=src --cov-report=html
```

## 📁 Structura Proiectului

```
Proiect_Calitate_Aer/
│
├── 📂 src/                          # Cod sursă
│   ├── __init__.py                  # Package initialization
│   ├── data_collection.py           # 🔹 Modul colectare date (Student 1)
│   ├── model.py                     # 🔹 Modul ML predicție (Student 2)
│   └── app.py                       # 🔹 Dashboard Streamlit (Student 3)
│
├── 📂 tests/                        # Teste unitare și integrare
│   ├── __init__.py
│   ├── test_data_collection.py      # Teste colectare date
│   ├── test_model.py                # Teste model ML
│   └── test_integration.py          # Teste end-to-end
│
├── 📂 data/                         # Date (generat după rulare)
│   └── training_data.csv            # Dataset antrenare
│
├── 📂 models/                       # Modele antrenate (generat)
│   ├── pm25_model.joblib            # Model Random Forest
│   └── pm25_model_metrics.json      # Metrici performanță
│
├── 📂 docs/                         # Documentație tehnică
│   ├── TECHNICAL.md                 # Documentație tehnică
│   └── USAGE.md                     # Ghid utilizare
│
├── 📄 requirements.txt              # Dependențe Python
├── 📄 .env.example                  # Template variabile mediu
├── 📄 .gitignore                    # Git ignore rules
├── 📄 README.md                     # Acest fișier
├── 📄 QUICKSTART.md                 # Ghid rapid
├── 📄 CONTRIBUTING.md               # Ghid contribuții
├── 📄 CHANGELOG.md                  # Istoric versiuni
└── 📄 LICENSE                       # Licență MIT
```

---

## 🧠 Caracteristici Model

<div align="center">

| Aspect | Detalii |
|--------|---------|
| **Algoritm** | Random Forest Regressor |
| **Estimatori** | 100 arbori de decizie |
| **Features (11)** | temperatură, umiditate, presiune, viteză vânt, direcție vânt, nebulozitate, ora zilei, zi săptămână, lună, PM2.5 cu 24h în urmă, media PM2.5 din ziua anterioară |
| **Target** | PM2.5 (μg/m³) |
| **Validare** | Împărțire cronologică: primele 80% din ore pentru antrenare, ultimele 20% pentru testare |
| **Metrici** | RMSE, MAE, R² Score |
| **Baseline-uri** | Media PM2.5 din antrenare și persistență 24h (aceeași oră, ziua anterioară) |
| **Rezultate** | Generate la fiecare antrenare în `models/pm25_model_metrics.json` |

</div>

### 📏 Rezultate pe setul de test (București, ~90 de zile de date orare, ultimele 20% din ore = 425 de ore)

| Model | RMSE (μg/m³) | MAE (μg/m³) |
|-------|-------------|-------------|
| **Random Forest (meteo + PM2.5 din ziua anterioară)** | **15.49** | **11.57** |
| Random Forest doar cu meteo și timp (versiunea anterioară) | 17.09 | 11.80 |
| Baseline: persistență 24h (aceeași oră, ziua anterioară) | 16.24 | 12.19 |
| Baseline: media din antrenare | 20.94 | 15.25 |

- Modelul bate ambele baseline-uri: RMSE cu ~5% mai mic decât persistența 24h și cu ~26% mai mic decât media constantă.
- Adăugarea valorilor PM2.5 anterioare a redus RMSE de la 17.09 la 15.49; `pm25_lag_24h` a devenit cel mai important feature.
- R² pe test este 0.36, față de 0.97 pe antrenare: modelul face overfitting, iar PM2.5 la 24h distanță rămâne greu de prezis doar din vreme. Pași următori: limitarea adâncimii arborilor și validare pe mai multe ferestre de timp.

Cifrele se schimbă la fiecare reantrenare, pe măsură ce se actualizează datele.

---

## 📊 Categorii Calitate Aer (EPA)

| PM2.5 (μg/m³) | Categorie | Descriere |
|---------------|-----------|-----------|
| 0-12 | 🟢 **Bună** | Calitatea aerului este satisfăcătoare |
| 12-35.4 | 🟡 **Moderată** | Calitate acceptabilă pentru majoritatea oamenilor |
| 35.4-55.4 | 🟠 **Nesănătoasă (sensibili)** | Grupuri sensibile pot fi afectate |
| 55.4-150.4 | 🔴 **Nesănătoasă** | Toată lumea poate fi afectată |
| 150.4-250.4 | 🟣 **Foarte nesănătoasă** | Avertisment pentru sănătate |
| 250.4+ | 🔴 **Periculoasă** | Alertă de sănătate |

---

## 📚 Documentație

- 📖 [Quick Start Guide](QUICKSTART.md) - Ghid rapid de început
- 🔧 [Technical Documentation](docs/TECHNICAL.md) - Documentație tehnică detaliată
- 📘 [Usage Guide](docs/USAGE.md) - Ghid complet de utilizare
- 🤝 [Contributing Guidelines](CONTRIBUTING.md) - Cum să contribui
- 📝 [Changelog](CHANGELOG.md) - Istoric versiuni
- 🗺️ [Roadmap](ROADMAP.md) - Planuri de dezvoltare viitoare
- 🛡️ [Security Policy](SECURITY.md) - Politică de securitate
- 📜 [Code of Conduct](CODE_OF_CONDUCT.md) - Cod de conduită

---

## 👥 Echipa

**Grupa 421 B - Proiect Calitate Aer**

| Student | Rol | Responsabilități |
|---------|-----|------------------|
| **[Berciu Antonio](https://github.com/berciu4)** | Data Engineer | 📡 Colectare date PM2.5 & meteo, integrare API-uri · [LinkedIn](https://www.linkedin.com/in/antonio-berciu-827396450/) |
| **[Munteanu Radu](https://github.com/radustst)** | ML Engineer, QA & Documentation | 🤖 Dezvoltare model Random Forest, evaluare performanță, 📝 testare, documentație tehnică |
| **[Roman Silviu](https://github.com/silviuroman-netizen)** | Frontend Developer | 🎨 Dashboard Streamlit, vizualizări interactive · [LinkedIn](https://www.linkedin.com/in/silviu-stefan-roman-115219450/) |

---

## 🤝 Contribuții

Contribuțiile sunt binevenite! Vă rugăm citiți [CONTRIBUTING.md](CONTRIBUTING.md) pentru detalii despre procesul nostru de contribuție.

### Cum să contribui:

1. 🍴 Fork repository-ul
2. 🌿 Creați un branch (`git checkout -b feature/AmazingFeature`)
3. 💾 Commit modificările (`git commit -m 'Add some AmazingFeature'`)
4. 📤 Push pe branch (`git push origin feature/AmazingFeature`)
5. 🔄 Deschideți un Pull Request

---

## 📄 Licență

Acest proiect este licențiat sub **MIT License** - vezi fișierul [LICENSE](LICENSE) pentru detalii.

---

## 🙏 Mulțumiri

- **Open-Meteo** pentru API-urile gratuite de calitate a aerului, meteo și geocoding
- **Copernicus Atmosphere Monitoring Service (CAMS)** pentru datele PM2.5
- **Streamlit** pentru framework-ul de vizualizare
- **scikit-learn** pentru biblioteca de machine learning

---

## 📞 Contact & Suport

Dacă aveți întrebări sau sugestii:

- 📧 Email: radustmunteanu@gmail.com
- 🐛 Issues: [GitHub Issues](https://github.com/radustst/Proiect_Calitate_Aer/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/radustst/Proiect_Calitate_Aer/discussions)

---

<div align="center">

**⭐ Dacă acest proiect v-a fost util, vă rugăm să-i dați o stea pe GitHub! ⭐**

Made with ❤️ by Echipa 421 B

</div>
