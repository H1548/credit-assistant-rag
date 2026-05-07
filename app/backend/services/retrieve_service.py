from retrieval.retrieve import Retrieval

class RetrievalService():
    def __init__(self):
        self.retriever  = Retrieval()
    def retrieve_context(self,vector_store,document_id, question):
        retrieved_docs = self.retriever.retrieve_context(question, vector_store, document_id)
        return retrieved_docs