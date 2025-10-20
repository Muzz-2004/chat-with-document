📄 Chat with Document (Groq Llama 3 + Streamlit)

A simple **LLM-powered Streamlit app** that lets you **chat with your PDF or text documents** using the **Groq API** (Llama 3.1 models).  
Upload a document, ask questions, and get AI-generated answers based only on your file’s content.

 🚀 Features

- 🧠 Uses **Groq Llama 3.1 models** (`llama-3.1-8b-instant')
- 📄 Supports **PDF**, **TXT**, and **DOCX** files
- ⚡ Fast, low-latency responses via **Groq Cloud API**
- 🔍 Semantic document search using **FAISS vector database**
- 🌐 Deployable directly to **Streamlit Cloud**

---

## 🧰 Tech Stack

| Component | Tool |
|------------|------|
| Framework | Streamlit |
| Embeddings | SentenceTransformers (`all-MiniLM-L6-v2`) |
| Vector Store | FAISS |
| LLM Provider | Groq Cloud |
| Language | Python 3.9+ |

---

## 📂 Project Structure

chat-with-doc-groq/
│
├── app.py # Main Streamlit app
│
├── modules/
│ ├── loader.py # Document loader (PDF, TXT, DOCX)
│ ├── splitter.py # Text chunk splitter
│ ├── embeddings.py # Embedding + FAISS logic
│ ├── retriever.py # Context retriever
│ └── llm.py # Groq API integration
│
├── data/
│ └── uploaded_docs/ # Uploaded files (ignored by git)
│
├── vectorstore/
│ └── faiss_index.pkl # FAISS vector database
│
├── requirements.txt # Python dependencies
├── .gitignore # Ignore keys and local cache
└── README.md # Documentation


## ⚙️ Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/yourusername/chat-with-doc-groq.git
cd chat-with-doc-groq
2️⃣ Install dependencies
bash
Copy code
pip install -r requirements.txt
3️⃣ Set up your Groq API key
Option A: Local development
Create a .env file:
GROQ_API_KEY=gsk_your_real_groq_key_here

Option B: Streamlit Cloud
In your Streamlit Cloud dashboard → Settings → Secrets
Add:
GROQ_API_KEY="gsk_your_real_groq_key_here"

▶️ Run the App
streamlit run app.py
Then open http://localhost:8501

**🧩 Model Options**

You can switch between Groq models by editing MODEL in modules/llm.py:
MODEL = "llama-3.1-8b-instant"     

**🛠️ Environment Variables**

Variable	Description
GROQ_API_KEY	Your Groq Cloud API key

**🧠 How It Works**

Upload Document → The app extracts text from PDF/DOCX/TXT.
Chunking → Text is split into smaller overlapping chunks.
Embedding → Each chunk is converted to a vector using SentenceTransformers.
Vector Search → On a question, FAISS retrieves the most relevant chunks.
LLM Response → Groq’s Llama 3 model generates an answer based only on those chunks.

**☁️ Deployment (Streamlit Cloud)**

Push the project to your GitHub repo
Go to https://streamlit.io/cloud
Connect the repo and deploy
Add your GROQ_API_KEY in Streamlit Secrets

**❤️ Credits**
Built with:

Streamlit
Groq Cloud
LangChain
SentenceTransformers
FAISS

