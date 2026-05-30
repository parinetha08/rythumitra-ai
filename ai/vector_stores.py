from langchain_community.vectorstores import FAISS

DB_PATH = "vector_db"

def load_vector_store(embeddings):

    return FAISS.load_local(
        DB_PATH,
        embeddings,
        allow_dangerous_deserialization=True
    )