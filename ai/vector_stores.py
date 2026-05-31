import os
from langchain_community.vectorstores import FAISS
import os
from langchain_community.vectorstores import FAISS

DB_PATH = "vector_db"

def load_vector_store(embeddings):
    """
    Loads the local FAISS vector store database from disk.
    Includes validation to prevent crashes if the index directory is missing.
    """
    # 1. Validation check: If the database files don't exist yet, return None
    if not os.path.exists(DB_PATH):
        print(f"⚠️ Warning: Database folder '{DB_PATH}' does not exist on disk yet.")
        return None

    try:
        # 2. Safely load the local FAISS instance
        return FAISS.load_local(
            folder_path=DB_PATH,
            embeddings=embeddings,
            allow_dangerous_deserialization=True  # Required by LangChain for local pickle security
        )
    except Exception as e:
        print(f"⚠️ Error loading local FAISS vector store: {e}")
        return None