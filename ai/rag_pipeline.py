from .embeddings import get_embedding_model
from .vector_stores import load_vector_store

class RAGPipeline:

    def __init__(self):

        embeddings = get_embedding_model()

        self.db = load_vector_store(
            embeddings
        )

    def retrieve_context(self, query):

        docs = self.db.similarity_search(
            query,
            k=4
        )

        return "\n".join(
            [doc.page_content for doc in docs]
        )