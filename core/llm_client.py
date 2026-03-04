from openai import OpenAI
from config import MAX_TOKENS, TEMPERATURE
import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
)


def sanitize_output(text: str) -> str:
    """
    Ensures only one question is returned.
    If model accidentally returns multiple questions,
    keep only the first one.
    """

    if not text:
        return text

    # Split by question marks and keep first full question
    if "?" in text:
        parts = text.split("?")
        return parts[0].strip() + "?"

    return text.strip()


def call_llm(messages):
    try:
        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=messages,
            max_tokens=MAX_TOKENS,
            temperature=TEMPERATURE,
        )

        content = response.choices[0].message.content.strip()

        # Enforce single question behavior
        content = sanitize_output(content)

        st.session_state["api_status"] = "healthy"
        st.session_state["active_model"] = "llama3-groq"

        return content

    except Exception as e:
        print("Groq API Error:", str(e))

        st.session_state["api_status"] = "failed"
        st.session_state["active_model"] = "fallback"

        return (
            "We are experiencing a temporary system issue while "
            "generating the next interview question. Please try again."
        )