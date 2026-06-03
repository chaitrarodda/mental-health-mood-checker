import streamlit as st
from textblob import TextBlob
import random

st.set_page_config(
    page_title="Mental Health Mood Checker",
    page_icon="🧠",
    layout="wide"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>

.main {
    background: linear-gradient(135deg,#0f172a,#1e293b);
}

.big-title{
    text-align:center;
    font-size:55px;
    font-weight:bold;
    color:white;
}

.sub-title{
    text-align:center;
    color:#cbd5e1;
    font-size:20px;
    margin-bottom:30px;
}

.stTextArea textarea{
    background-color:#1e293b;
    color:white;
    border-radius:15px;
    border:2px solid #38bdf8;
}

.stButton>button{
    width:100%;
    background:linear-gradient(90deg,#06b6d4,#3b82f6);
    color:white;
    border:none;
    border-radius:12px;
    padding:12px;
    font-size:18px;
    font-weight:bold;
}

.mood-card{
    padding:25px;
    border-radius:20px;
    text-align:center;
    color:white;
    font-size:24px;
    font-weight:bold;
}

.quote-box{
    background:#1e293b;
    padding:20px;
    border-radius:15px;
    color:white;
    font-size:20px;
}

.tip-box{
    background:#0f766e;
    padding:15px;
    border-radius:15px;
    color:white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- DATA ---------------- #

happy_quotes = [
    "Keep smiling, your positivity is contagious.",
    "Happiness is a choice, choose it daily.",
    "Your smile can brighten someone's day.",
    "Great things are coming your way."
]

sad_quotes = [
    "Every storm eventually runs out of rain.",
    "You are stronger than you think.",
    "Better days are ahead.",
    "Take things one step at a time."
]

angry_quotes = [
    "Take a deep breath before reacting.",
    "Peace begins with patience.",
    "Respond, don't react.",
    "Calmness is your superpower."
]

neutral_quotes = [
    "Small progress is still progress.",
    "Stay focused and keep moving.",
    "Consistency beats perfection.",
    "Believe in your journey."
]

# ---------------- HEADER ---------------- #

st.markdown(
    '<div class="big-title">🧠 Mental Health Mood Checker</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="sub-title">AI-Powered Sentiment Analysis & Wellness Recommendations</div>',
    unsafe_allow_html=True
)

# ---------------- INPUT ---------------- #

text = st.text_area(
    "💭 Tell me how you're feeling today",
    height=180
)

# ---------------- BUTTON ---------------- #

if st.button("✨ Analyze My Mood"):

    if text.strip() == "":
        st.warning("Please enter your thoughts first.")
    else:

        analysis = TextBlob(text)
        polarity = analysis.sentiment.polarity

        st.divider()

        # HAPPY
        if polarity > 0.3:

            mood = "Happy 😊"
            color = "#16a34a"
            quote = random.choice(happy_quotes)

            recommendations = [
                "🌞 Continue doing things you enjoy",
                "🏃 Stay active and exercise",
                "🎯 Work towards your goals",
                "👨‍👩‍👧 Spend time with loved ones"
            ]

        # SAD
        elif polarity < -0.3:

            mood = "Sad 😔"
            color = "#dc2626"
            quote = random.choice(sad_quotes)

            recommendations = [
                "🎵 Listen to calming music",
                "🚶 Take a short walk",
                "📖 Journal your thoughts",
                "🤝 Talk to someone you trust"
            ]

        # ANGRY
        elif polarity < 0:

            mood = "Angry 😠"
            color = "#f97316"
            quote = random.choice(angry_quotes)

            recommendations = [
                "🧘 Practice deep breathing",
                "🎧 Listen to relaxing sounds",
                "☕ Take a short break",
                "🚶 Go for a walk"
            ]

        # NEUTRAL
        else:

            mood = "Neutral 😐"
            color = "#3b82f6"
            quote = random.choice(neutral_quotes)

            recommendations = [
                "📚 Learn something new",
                "🎯 Set a small goal",
                "💧 Stay hydrated",
                "🛌 Get proper rest"
            ]

        # Mood Card

        st.markdown(
            f"""
            <div class="mood-card"
            style="background:{color};">
            Mood Detected: {mood}
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### 💡 Motivational Quote")

            st.markdown(
                f"""
                <div class="quote-box">
                {quote}
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:

            st.markdown("### 📊 Sentiment Strength")

            score = round((polarity + 1) / 2, 2)

            st.progress(score)

            st.metric(
                label="Mood Score",
                value=f"{round(polarity,2)}"
            )

        st.write("")

        st.markdown("## 🌿 Personalized Recommendations")

        for item in recommendations:
            st.markdown(
                f"""
                <div class="tip-box">
                {item}
                </div>
                <br>
                """,
                unsafe_allow_html=True
            )

        st.balloons()

# ---------------- FOOTER ---------------- #

st.markdown("---")
st.caption("Built with Python • Streamlit • TextBlob")