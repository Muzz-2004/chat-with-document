from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import os
import pickle

model = SentenceTransformer("all-MiniLM-L6-v2")

def create_vectorstore(text_chunks, save_path="vectorstore/faiss_index.pkl"):
    vectors = model.encode(text_chunks)
    index = faiss.IndexFlatL2(vectors.shape[1])
    index.add(np.array(vectors))

    with open(save_path, "wb") as f:
        pickle.dump((index, text_chunks), f)

def load_vectorstore(path="vectorstore/faiss_index.pkl"):
    with open(path, "rb") as f:
        return pickle.load(f)

def search_similar(query, k=3, path="vectorstore/faiss_index.pkl"):
    index, text_chunks = load_vectorstore(path)
    q_vec = model.encode([query])
    distances, indices = index.search(q_vec, k)
    return [text_chunks[i] for i in indices[0]]
