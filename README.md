# Self-Healing RAG

Ask questions about your own text files using a language model that runs on your computer. If an answer looks weak, the app tries again, and after three tries it says it doesn't know.

## How it works

1. Finds the passage in `data/` closest to your question.
2. Asks a local model (Phi, through Ollama) to answer.
3. Checks the answer with simple keyword rules.
4. Tries again if the check fails, up to three times.
5. Falls back to "I don't know based on the provided data."

## Known limits

- The check looks for words. It does not compare the answer with the passage, so a made-up answer can pass.
- The web app only accepts answers that mention "machine learning", because it was built around the sample file. It won't work on other topics yet.

## Run it

You need Python and [Ollama](https://ollama.com).

```bash
ollama pull phi
pip install -r requirements.txt
python -m streamlit run app.py   # web app
python main.py                   # command line
```

Built with LlamaIndex, Ollama, Hugging Face embeddings and Streamlit.

## License

MIT
