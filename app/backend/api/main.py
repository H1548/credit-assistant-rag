from fastapi import FastAPI, UploadFile, File, HTTPException
from api.routes import upload
from api.routes.upload import lifespan
from api.routes import health
app = FastAPI(
    title="Credit Research RAG API",
    description="RAG API for credit research document analysis",
    version="0.1.0",
    lifespan= lifespan,
)

app.include_router(health.router)
app.include_router(upload.router)



