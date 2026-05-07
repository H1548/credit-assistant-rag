from fastapi import FastAPI, APIRouter, UploadFile, File, HTTPException
from model.schema import UploadResponse, AskRequest,CreditRiskAnswer
from contextlib import asynccontextmanager
from services.pipeline_service import PipelineService

router = APIRouter()

@asynccontextmanager
async def lifespan(app: FastAPI):
    global pipeline_service
    pipeline_service = PipelineService()
    yield

@router.post("/documents/upload", response_model=UploadResponse)
async def upload_document(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    contents = await file.read()
    global vec_store
    vec_store, document_id, num_chunks, filename = pipeline_service.store_document(contents, file.filename)
    
    return {
        "document_id": document_id,
        "filename" : filename, 
        "chunks_created": num_chunks, 
        "status": "indexed"
    }

@router.post("/ask", response_model=CreditRiskAnswer)
def ask_question(request: AskRequest):
    result, retrieved_docs = pipeline_service.answer_question(
        question=request.question,
        document_id=request.document_id, 
        updated_vec_store = vec_store
    )
    return result