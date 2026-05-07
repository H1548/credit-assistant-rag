from ingestion.chunk import Chunking
from ingestion.ingest import Ingestion
from uuid import uuid4
from pathlib import Path

class IngestionService():
    def __init__(self):
        self.chunkate = Chunking()
        self.ingest = Ingestion()
    def ingestInput(self, filename, pdf_bytes):
        document_id = self.createDocID(filename)
        doc_pages = self.ingest.load_pdf_text(pdf_bytes, filename)
        chunked_text = self.chunkate.chunk_text(doc_pages)
        return chunked_text, document_id, filename
    def createDocID(self, filename):

        stem = Path(filename).stem.lower().replace(" ", "_")
        unique_id = uuid4().hex[:8]
        return f"{stem}_{unique_id}"
