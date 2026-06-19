# ⚡ SENTIMENT//ACID — Sentiment Analysis Web App
### QSkill Python Development Internship — Task 3
**Author:** Sourabh Saw | **GitHub:** [@Sourabhsaw1](https://github.com/Sourabhsaw1)

---

## 🎯 Objective
A Flask web application that performs **sentiment analysis** on user-entered text using **TextBlob**, classifying text as Positive, Negative, or Neutral with polarity and subjectivity scores. Built with an **Acid Graphic / Liquid Chrome** design aesthetic.

---

## 📁 Project Structure
```
sentiment-analyzer/
│
├── app.py               ← Flask backend
├── requirements.txt     ← Dependencies
├── README.md            ← This file
└── templates/
    └── index.html       ← Frontend (Acid Graphic UI)
```

---

## 🛠️ Tech Stack
| Layer | Technology |
|-------|-----------|
| Backend | Flask 3.x (Python) |
| NLP Engine | TextBlob |
| Frontend | HTML + CSS + Vanilla JS |
| Deployment | Render.com |
| Design | Acid Graphic / Liquid Metal |

---

## ▶️ Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run Flask app
python app.py
```

Open: **http://localhost:5000**

---

## ✨ Features
- 📝 Real-time text sentiment analysis
- 📊 Polarity score (-1 to +1)
- 🎯 Subjectivity score (0 to 1)
- ⚡ Intensity detection (HIGH / MED / LOW)
- 🎨 Dynamic color UI (Green=Positive, Magenta=Negative, Cyan=Neutral)
- 📱 Responsive design

---

## 🚀 Deployment (Render.com)
1. Push to GitHub
2. Go to [render.com](https://render.com) → New Web Service
3. Connect this repo
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`

---

## 🏢 Internship Details
- **Organization:** QSkill (Squarcell Resource India Pvt. Ltd)
- **Domain:** Python Development
- **Duration:** 1st June – 1st July 2026
- **Mode:** Virtual | **Stipend:** Unpaid
