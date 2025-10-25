import streamlit as st
from dotenv import load_dotenv
from utils.summarizer_model import TextSummarizer

# Load environment variables
load_dotenv()

# Initialize summarizer
summarizer = TextSummarizer()

# Streamlit UI setup
st.set_page_config(page_title="Text Summarizer - Groq + FLAN-T5", page_icon="📝")
st.title("📝 Text Summarizer using Groq + FLAN-T5")
st.markdown("Summarize long text instantly using **Groq’s high-speed inference** and **FLAN-T5** for language understanding.")

# Input area
text = st.text_area("Enter text to summarize:", placeholder="Paste an article, essay, or paragraph here...")

# Run summarization
if st.button("Summarize"):
    if text.strip():
        summary = summarizer.summarize(text)
        st.subheader("🔍 Summary:")
        st.write(summary)
    else:
        st.warning("Please enter some text before summarizing.")
