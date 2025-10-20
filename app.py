import streamlit as st
from modules.loader import load_pdf_text
from modules.splitter import split_text
from modules.embeddings import create_vectorstore, search_similar
from modules.llm import query_groq
import os

st.set_page_config(page_title="Chat with Document (Groq)", page_icon="📄")

st.title("📄 Chat with Your Document (Groq-Powered)")
st.markdown("Upload a document and chat with it using **Groq Llama 3** 🚀")

uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file:
    with st.spinner("Processing document..."):
        text = load_pdf_text(uploaded_file)
        chunks = split_text(text)
        os.makedirs("vectorstore", exist_ok=True)
        create_vectorstore(chunks)
    st.success("Document processed and indexed!")

question = st.text_input("Ask a question about the document:")

if question:
    with st.spinner("Thinking..."):
        relevant = search_similar(question)
        context = "\n\n".join(relevant)
        answer = query_groq(context, question)
    st.markdown("### 🧠 Answer:")
    st.write(answer)
