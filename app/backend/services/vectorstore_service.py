from vectorstore.vector_store import VectorStore
from retrieval.retrieve import Retrieval
from dotenv import load_dotenv

load_dotenv()

class VectorService():
    def __init__(self):
        self.vec_store = VectorStore()
        self.retriever  = Retrieval()

    def store_and_retrieve(self, chunks,document_id):
          
        collection = self.vec_store.get_collection()
        self.vec_store.add_chunks_to_vector_store(chunks,document_id, collection)

        return self.vec_store

