import streamlit as st
import requests

# Get key safely (works for local + Streamlit Cloud)
GROQ_API_KEY = (
    st.secrets.get("GROQ_API_KEY")
    if "GROQ_API_KEY" in st.secrets
    else None
)

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama-3.1-8b-instant"

def query_groq(context, question):
    if not GROQ_API_KEY:
        return "❌ Error: Missing GROQ_API_KEY. Please set it in Streamlit secrets."

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""
    You are a helpful assistant. Use the following context to answer the question.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": "You are a helpful assistant for document Q&A."},
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.3
    }

    response = requests.post(GROQ_URL, headers=headers, json=payload)

    # Handle non-200 responses gracefully
    if response.status_code != 200:
        return f"❌ API Error {response.status_code}: {response.text}"

    data = response.json()

    # Defensive check for missing keys
    if "choices" not in data or len(data["choices"]) == 0:
        return f"⚠️ Unexpected response format: {data}"

    return data["choices"][0]["message"]["content"]
