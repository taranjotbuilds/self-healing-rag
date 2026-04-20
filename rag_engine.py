from llama_index.core import VectorStoreIndex, SimpleDirectoryReader
from llama_index.core.node_parser import SentenceSplitter
from llama_index.llms.ollama import Ollama
from llama_index.embeddings.huggingface import HuggingFaceEmbedding


def setup_rag():
    documents = SimpleDirectoryReader("data").load_data()

    splitter = SentenceSplitter(chunk_size=100, chunk_overlap=20)
    nodes = splitter.get_nodes_from_documents(documents)

    llm = Ollama(
        model="phi",
        request_timeout=120.0,
        additional_kwargs={"num_predict": 150}
    )

    embed_model = HuggingFaceEmbedding(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    index = VectorStoreIndex(nodes, embed_model=embed_model)

    query_engine = index.as_query_engine(
        llm=llm,
        similarity_top_k=1,
        response_mode="compact"
    )

    return query_engine