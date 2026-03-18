# AI-Native News Experience

An AI-powered personalized news experience that transforms how users consume business news — moving beyond static articles into dynamic, user-centric insights.

🚀 Overview

Traditional news platforms deliver the same content to everyone. This project introduces an AI-native news system that adapts content based on user preferences, summarizes articles intelligently, and generates multimedia outputs like audio and video.

## Setup

git clone https://github.com/Sayanprogramming/ai-news-platform.git
cd ai-news-platform

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt

✨ Features

🔍 Personalized News Feed

Tailors news based on user interests

🤖 AI-Based Summarization

Converts long articles into concise insights

📊 Sentiment Analysis

Detects tone of news (positive/negative/neutral)

🔊 Text-to-Speech

Generates audio summaries

🎥 News Video Generation

Converts news into short video format

📁 Modular Architecture

Clean separation of logic (modules, utils, UI)

### 📊 Personalized Newsroom

* Tailors news content based on user profiles:

  * Investor → Market insights 📈
  * Startup Founder → Business insights 🚀
  * Student → Simplified explanations 📘

---

### 🧭 News Navigator

* Converts raw news into structured briefings
* Helps users quickly understand multiple news points

---

### 🎬 AI News Video Studio

* Converts text news into cinematic videos
* Includes:

  * 🎙️ AI-generated voice narration
  * 🎨 Styled visual frames
  * 🎥 Automated video rendering

---

### 📈 Story Arc Tracker

* Tracks how a news story evolves over time
* Uses stored history data

---

### 🌐 Vernacular News Engine

* Translates news into multiple languages
* Makes news accessible to regional audiences

---

## 🏗️ Project Structure

```
ai_news_platform/
│
├── ui/
│   └── streamlit_app.py        # Main Streamlit UI
│
├── modules/
│   ├── summarizer.py           # Text summarization
│   ├── recommender.py          # News filtering
│   ├── sentiment.py            # Sentiment analysis
│   ├── translator.py           # Language translation
│   ├── story_tracker.py        # Story evolution tracking
│   ├── navigator.py            # News structuring
│   └── video_generator.py      # AI video generation
│
├── data/
│   ├── history.json
│   └── user_profile.json
│
├── outputs/
│   ├── audio.mp3
│   └── news_video.mp4
│
├── config.py                   # API keys/config
├── requirements.txt
└── README.md
```

---

## ⚙️ Tech Stack

* **Frontend:** Streamlit

* **Backend:** Python

* **AI/NLP Tools:**
  * TextBlob (sentiment analysis)
  * Deep Translator (translation)

* **Multimedia:**
  * gTTS / pyttsx3 (text-to-speech)
  * MoviePy (video generation)
  * PIL (image generation)

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone 
cd ai-news-platform
```

---

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate     # Mac/Linux
venv\Scripts\activate        # Windows
```

---

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the App

```bash
streamlit run ui/streamlit_app.py
```

Then open:

```
http://localhost:8501
```

---

## 🔐 Configuration

Edit `config.py` to add your API keys:

```python
API_KEY = ""
```

⚠️ **Important:** Never commit real API keys. Use `.env` in production.

---

## 🎥 Example Output

* Generated audio → `audio.mp3`
* Generated video → `output_video.mp4`

---

## 🧠 How It Works

1. User inputs news text
2. System processes via modules:

   * Summarization
   * Sentiment analysis
   * Translation
3. Optional:

   * Convert into narrated video
4. Output displayed via Streamlit UI

---

## 📌 Future Improvements

* 🔗 Real-time news API integration
* 🤖 Advanced LLM-based summarization
* 🎯 Better recommendation engine
* 🌍 More language support
* ☁️ Deployment (AWS / Docker)
---

## 👨‍💻 Author

Sayan Sadhu

---

## ⭐ Contributing

Pull requests are welcome! For major changes, open an issue first.

📜 License

This project is for academic and educational purposes.