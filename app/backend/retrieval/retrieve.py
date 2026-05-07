
class Retrieval(): 

    def retrieve_context(self, question: str,vectorStore,document_id, n_results: int = 5 ) -> list[dict]:
        collection = vectorStore.get_collection()

        results = collection.query(
            query_texts=[question],
            n_results=n_results,
            where={"document_id": document_id}
        )

        retrieved = []

        documents = results["documents"][0]
        metadatas = results["metadatas"][0]

        for doc, metadata in zip(documents, metadatas):
            retrieved.append(
                {
                    "text": doc,
                    "document_id": metadata["document_id"],
                    "source": metadata["source"],
                    "page": metadata["page"],
                }
            )

        return retrieved