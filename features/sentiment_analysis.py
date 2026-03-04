import streamlit as st
from transformers import pipeline


@st.cache_resource
def load_sentiment_model():
    return pipeline("sentiment-analysis")


def analyze_sentiment(text):
    model = load_sentiment_model()
    result = model(text)[0]
    return result["label"]