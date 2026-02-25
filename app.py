import streamlit as st
from summarize import generate_summary, generate_sentiment, generate_insights

st.set_page_config(page_title="AI Smart Notes", layout="centered")

st.title("🏥 AI Smart Notes Generator")

feedback_input = st.text_area(
    "Paste patient feedback (one per line):",
    height=200
)

if st.button("Generate Smart Notes"):

    if not feedback_input.strip():
        st.warning("Please enter feedback.")
    else:

        feedback_list = [f.strip() for f in feedback_input.split("\n") if f.strip()]

        summary = generate_summary(feedback_list)
        sentiment = generate_sentiment(feedback_list)
        insights = generate_insights(feedback_list)

        st.success("Analysis Completed ✅")

        st.subheader("📄 Smart Summary")
        st.write(summary)

        st.subheader("😊 Sentiment Analysis")
        st.write(sentiment)

        st.subheader("💡 Actionable Improvements")
        st.text(insights)