from services.ingestion_service import IngestionService
from services.vectorstore_service import VectorService
from services.llm_serivce import LLMService
from services.validation_service import ValiationService
from services.retrieve_service import RetrievalService

from model.schema import CreditRiskAnswer
import json


class PipelineService():
    def __init__(self):
        self.ingestion_service = IngestionService()
        self.vector_service = VectorService()
        self.retrieval_service = RetrievalService()
        self.llm_serivce = LLMService()
        self.val_service = ValiationService()
        self.output_targ_schema = CreditRiskAnswer.model_json_schema()
        self.schema = CreditRiskAnswer

    def store_document(self,pdf_bytes, filename):
        chunked_text, document_id, filename = self.ingestion_service.ingestInput(filename, pdf_bytes)
        updated_vec_store = self.vector_service.store_and_retrieve(chunked_text, document_id)
        return updated_vec_store, document_id, len(chunked_text), filename
        
    def answer_question(self, question,document_id ,updated_vec_store):
        retrieved_docs = self.retrieval_service.retrieve_context(updated_vec_store, document_id, question)
        output = self.llm_serivce.generate_response(retrieved_docs,question, self.output_targ_schema)
        output_dict = json.loads(output)
        validated_output = self.val_service.validation_check(output_dict, self.schema)
        return validated_output, retrieved_docs