import chromadb
from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction


class VectorStore(): 
    def get_collection(self):
        client = chromadb.PersistentClient(path="./chroma_db")

        embedding_function = OpenAIEmbeddingFunction(
            model_name="text-embedding-3-small"
        )

        collection = client.get_or_create_collection(
            name="credit_research_docs",
            embedding_function=embedding_function
        )

        return collection

    def add_chunks_to_vector_store(self,chunks: list[dict],document_id,  collection):

        ids = []
        documents = []
        metadatas = []

        for i, chunk in enumerate(chunks):
            ids.append(f"{document_id}_chunk_{i}")
            documents.append(chunk["text"])
            metadatas.append(
                {
                    "document_id": document_id,
                    "source": chunk["source"],
                    "page": chunk["page"],
                }
            )

        collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas,
        )
