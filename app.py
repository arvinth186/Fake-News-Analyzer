import streamlit as st
import requests




# -------------------------
# Config
# -------------------------
API_URL = "http://localhost:8000/predict"   # change later when deployed

st.set_page_config(
    page_title="Fake News Analyzer",
    page_icon="📰",
    layout="centered"
)

# -------------------------
# UI
# -------------------------
st.title("📰 Fake News Detection")
st.write("This app uses a **FastAPI ML backend** to classify news as Fake or Real.")

news_text = st.text_area(
    "Enter news text",
    height=200,
    placeholder="Paste the news article or headline here..."
)

# -------------------------
# Predict Button
# -------------------------
if st.button("Analyze News"):

    if news_text.strip() == "":
        st.warning("⚠️ Please enter some text.")
    else:
        with st.spinner("Analyzing..."):

            try:
                response = requests.post(
                    API_URL,
                    json={"text": news_text},
                    timeout=20
                )

                if response.status_code == 200:
                    result = response.json()

                    label = result["predicted_label"]
                    confidence = result["confidence"]

                    if label == "Fake":
                        st.error(f"🚨 Prediction: **{label}**")
                    else:
                        st.success(f"✅ Prediction: **{label}**")

                    st.progress(confidence)
                    st.write(f"Confidence: **{confidence * 100:.2f}%**")

                else:
                    st.error("❌ API Error. Please try again.")

            except Exception as e:
                st.error(f"❌ Could not connect to API: {e}")
