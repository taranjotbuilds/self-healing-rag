# 🧠 Self-Healing RAG System

A Retrieval-Augmented Generation (RAG) system with a **self-healing mechanism** to improve answer reliability and prevent hallucinations.

---

## 🚀 Features

- 📚 Context-based answering using local data
- 🔁 Self-healing retry mechanism
- ❌ Rejects hallucinated responses
- 🧠 Uses local LLM (Ollama)
- 💻 Interactive UI with Streamlit

---

## 🧠 How It Works

1. User asks a question
2. System retrieves relevant context from local files
3. LLM generates an answer
4. System evaluates the answer
5. If weak → retries
6. If still weak → returns safe fallback

---

## ⚠️ Example Behavior

| Query | Output |
|------|--------|
| What is machine learning? | ✅ Correct answer |
| Explain artificial intelligence | ✅ Context-based answer |
| Explain quantum gravity | ❌ "I don't know based on the provided data." |

---

## 🛠️ Tech Stack

- Python
- LlamaIndex
- Ollama (Local LLM)
- HuggingFace Embeddings
- Streamlit

---

## ▶️ Run Locally

```bash
pip install -r requirements.txt
python -m streamlit run app.py