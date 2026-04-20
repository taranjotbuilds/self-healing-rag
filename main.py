from rag_engine import setup_rag
from evaluator import is_bad_answer
from utils import improve_query, clean_output


# -----------------------------
# 🔹 Initialize RAG system
# -----------------------------
query_engine = setup_rag()

# -----------------------------
# 🔹 User input
# -----------------------------
query = input("\n💬 Enter your question: ")
print("\n🔍 Asking:", query)

# -----------------------------
# 🔹 STRICT PROMPT (UPDATED)
# -----------------------------
strict_query = f"""
You are a strict question-answering system.

Rules:
- Answer ONLY from the provided context.
- If the answer is not explicitly in the context, say exactly:
  "I don't know based on the provided data."
- Do NOT use prior knowledge.
- Do NOT guess.
- Do NOT explain outside the context.

Question: {query}
"""

# -----------------------------
# 🔹 Self-healing loop
# -----------------------------
max_retries = 3
response = None
final_success = False

for attempt in range(max_retries):

    print(f"\n📊 Attempt {attempt+1}")

    try:
        response = query_engine.query(strict_query)
    except Exception:
        print("\n⚠️ Error occurred. Retrying...\n")
        strict_query = "Explain machine learning simply"
        continue

    if not is_bad_answer(response, query):
        final_success = True
        break

    print("⚠️ Answer weak. Improving query...\n")
    strict_query = improve_query(query)

# -----------------------------
# 🔹 Final decision
# -----------------------------
if not final_success:
    print("\n❌ Could not find a reliable answer.\n")
    print("Final Answer:")
    print("I don't know based on the provided data.")
else:
    final_answer = clean_output(response)

    print("\n📊 Final query used:", strict_query)
    print("\n✅ Final Answer:\n")
    print(final_answer)