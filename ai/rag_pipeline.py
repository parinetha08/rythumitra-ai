import os
from .embeddings import get_embedding_model
from .vector_stores import load_vector_store

class RAGPipeline:
    def __init__(self):
        """
        Initializes the embedding model and loads the local FAISS vector store.
        Includes a safety fallback if the vector database folder is missing.
        """
        print("🔍 Initializing Knowledge Base (RAG Pipeline)...")
        try:
            self.embeddings = get_embedding_model()
            
            # Use a safe check for the local database directory
            # Assuming DB_PATH defaults to 'vector_db' in vector_stores.py
            if os.path.exists("vector_db"):
                self.db = load_vector_store(self.embeddings)
                self.database_loaded = True
                print("✅ Vector database loaded successfully.")
            else:
                print("⚠️ Warning: 'vector_db' directory not found. Running in fallback/testing mode.")
                self.db = None
                self.database_loaded = False
                
        except Exception as e:
            print(f"⚠️ Error initializing vector database components: {e}")
            self.db = None
            self.database_loaded = False

    def retrieve_context(self, query):
        """
        Searches the FAISS vector database for relevant documentation.
        Returns a static fallback context string if the database isn't built yet.
        """
        if not query:
            return ""

        # If the database loaded perfectly, run semantic similarity search
        if self.database_loaded and self.db is not None:
            try:
                docs = self.db.similarity_search(query, k=3)
                return "\n".join([doc.page_content for doc in docs])
            except Exception as e:
                print(f"⚠️ Error during similarity search: {e}")
                # Fallthrough to safety text if search hits an internal bug

        # 🚀 Safe Fallback: Keeps the chatbot working during local testing
        return "Telangana government provides Rythu Bandhu financial support and structural investment assistance to local farmers for seeds, fertilizers, and field preparation."

def rag_pipeline():
    """
    Helper factory function to instantiate and return the RAG Pipeline object.
    Matches the function call signature expected in chatbot.py.
    """
    return RAGPipeline()