from sentence_transformers import SentenceTransformer


class EmbeddingGenerator:

    def __init__(self, model_name="all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def generate_embeddings(self, texts: list[str]):
        embeddings = self.model.encode(
            texts,
            convert_to_numpy=True
        )

        return embeddings