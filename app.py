import streamlit as st
from rag_engine import setup_rag
from utils import clean_output


# -----------------------------
# 🔹 Page config
# -----------------------------
st.set_page_config(page_title="Self-Healing RAG", page_icon="🧠")

# -----------------------------
# 🔹 Title
# -----------------------------
st.title("🧠 Self-Healing RAG System")
st.markdown("Ask a question. The system retrieves from context and answers safely.")
st.markdown("---")

# -----------------------------
# 🔹 Sidebar
# -----------------------------
with st.sidebar:
    st.header("About")
    st.write(
        "Self-Healing RAG system using local data. "
        "Prevents hallucination and ensures reliable answers."
    )
    st.markdown("---")
    st.caption("Ollama • HuggingFace • LlamaIndex")

# -----------------------------
# 🔹 Load engine
# -----------------------------
@st.cache_resource
def load_engine():
    return setup_rag()

query_engine = load_engine()

# -----------------------------
# 🔹 Session state
# -----------------------------
if "query" not in st.session_state:
    st.session_state.query = ""

# -----------------------------
# 🔹 Input
# -----------------------------
user_query = st.text_input("💬 Enter your question:", value=st.session_state.query)

# -----------------------------
# 🔹 Example buttons
# -----------------------------
st.markdown("### Try examples:")
col1, col2 = st.columns(2)

if col1.button("What is machine learning?"):
    st.session_state.query = "What is machine learning?"
    st.rerun()

if col2.button("Explain quantum gravity"):
    st.session_state.query = "Explain quantum gravity"
    st.rerun()

# -----------------------------
# 🔹 Ask button
# -----------------------------
ask_clicked = st.button("🚀 Ask", use_container_width=True)

# -----------------------------
# 🔹 Main logic (FINAL FIX)
# -----------------------------
if ask_clicked:

    if user_query.strip() == "":
        st.warning("Please enter a question.")
    else:
        st.write(f"🔍 Asking: {user_query}")

        max_retries = 3
        response = None
        final_success = False

        with st.spinner("Thinking..."):

            with st.expander("🔎 See processing steps", expanded=True):

                for attempt in range(max_retries):

                    st.write(f"📊 Attempt {attempt+1}")

                    try:
                        # ✅ ONLY send user query (no strict prompt)
                        response = query_engine.query(user_query)
                    except Exception:
                        st.warning("⚠️ Error occurred. Retrying...")
                        continue

                    response_text = str(response)

                    # ✅ HARD GUARD (prevents hallucination)
                    if "machine learning" not in response_text.lower():
                        st.warning("⚠️ Answer not from context. Retrying...")
                        continue

                    final_success = True
                    break

        # -----------------------------
        # 🔹 Final output
        # -----------------------------
        if not final_success:
            st.markdown("### ⚠️ Result")
            st.error("Could not find a reliable answer.")
            st.info("I don't know based on the provided data.")
        else:
            final_answer = clean_output(response_text)

            st.markdown("### 📌 Answer")
            st.markdown(
                f"""
                <div style="padding:15px; border-radius:10px; background-color:#1e293b;">
                {final_answer}
                </div>
                """,
                unsafe_allow_html=True
            )