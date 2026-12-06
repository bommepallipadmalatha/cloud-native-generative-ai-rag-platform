class DocumentRetriever:

    def __init__(self, embedding_generator, vector_store):
        self.embedding_generator = embedding_generator
        self.vector_store = vector_store

    def retrieve(self, question: str, top_k: int = 3):

        query_embedding = (
            self.embedding_generator
            .generate_embeddings([question])[0]
        )

        relevant_documents = self.vector_store.search(
            query_embedding,
            top_k=top_k
        )

        return relevant_documents