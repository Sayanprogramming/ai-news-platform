import streamlit as st
import sys
import os

# Fix module path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Imports
from modules.video_generator import generate_cinematic_video
from modules.translator import translate_news


# -------------------------------
# 🧠 App Config
# -------------------------------
st.set_page_config(page_title="AI News Platform", layout="centered")
st.title("🧠 AI-Native News Experience")

# Sidebar (ALL 5 FEATURES)
option = st.sidebar.selectbox(
    "Choose Feature",
    [
        "Personalized Newsroom",
        "News Navigator",
        "AI News Video Studio",
        "Story Arc Tracker",
        "Vernacular News Engine"
    ]
)

# -------------------------------
# 🟡 1. Personalized Newsroom
# -------------------------------
if option == "Personalized Newsroom":
    st.header("📊 Personalized Newsroom")

    profile = st.selectbox(
        "Select your profile",
        ["Investor", "Startup Founder", "Student"]
    )

    news_text = st.text_area("Enter News Article")

    if st.button("Generate Personalized View"):
        if news_text:
            st.success("📰 Personalized Output")

            if profile == "Investor":
                st.write("📈 Market Impact:")
                st.write(news_text[:200] + "...")

            elif profile == "Startup Founder":
                st.write("🚀 Business Insight:")
                st.write(news_text[:200] + "...")

            elif profile == "Student":
                st.write("📘 Simple Explanation:")
                st.write(news_text[:200] + "...")
        else:
            st.warning("Please enter news")


# -------------------------------
# 🔵 2. News Navigator
# -------------------------------
elif option == "News Navigator":
    st.header("🧭 News Navigator")

    news_text = st.text_area("Enter multiple news points")

    if st.button("Generate Briefing"):
        if news_text:
            st.success("📊 AI Briefing")

            st.subheader("🔹 Summary")
            st.write(news_text[:150] + "...")

            st.subheader("🔹 Key Insights")
            st.write("• Market trends\n• Growth signals\n• Risks")

            st.subheader("🔹 What to Watch")
            st.write("• Inflation\n• Policy changes\n• Global trends")
        else:
            st.warning("Please enter news")


# -------------------------------
# 🎥 3. AI News Video Studio
# -------------------------------
elif option == "AI News Video Studio":
    st.header("🎥 AI News Video Studio")

    news_text = st.text_area("Enter News for Video")

    if st.button("Generate Video"):
        if news_text:
            st.info("⏳ Generating video...")

            video_path = generate_cinematic_video(news_text)

            if video_path:
                st.success("✅ Video Generated!")
                st.video(video_path)
            else:
                st.error("❌ Video failed")
        else:
            st.warning("Please enter news")


# -------------------------------
# 📈 4. Story Arc Tracker
# -------------------------------
elif option == "Story Arc Tracker":
    st.header("📈 Story Arc Tracker")

    topic = st.text_input("Enter topic (e.g., Inflation, AI boom)")

    if st.button("Track Story"):
        if topic:
            st.success(f"Tracking: {topic}")

            st.subheader("🕒 Timeline")
            st.write("• Event 1 → News trigger")
            st.write("• Event 2 → Market reaction")

            st.subheader("👥 Key Players")
            st.write("• Government\n• Companies\n• Investors")

            st.subheader("📊 Sentiment")
            st.write("Positive ↗ / Negative ↘")

            st.subheader("🔮 What Next")
            st.write("Future predictions & trends")
        else:
            st.warning("Enter a topic")


# -------------------------------
# 🌍 5. Vernacular News Engine
# -------------------------------
elif option == "Vernacular News Engine":
    st.header("🌍 Vernacular News Engine")

    news_text = st.text_area("Enter English news")

    language = st.selectbox(
        "Choose Language",
        ["Hindi", "Bengali", "Tamil", "Telugu"]
    )

    lang_dict = {
        "Hindi": "hi",
        "Bengali": "bn",
        "Tamil": "ta",
        "Telugu": "te"
    }

    if st.button("Translate News"):
        if news_text:
            target_lang = lang_dict[language]

            translated_text = translate_news(news_text, target_lang)

            st.success("🌍 Translated News")
            st.subheader(f"{language} Output")
            st.info(translated_text)
        else:
            st.warning("Please enter news")