from fastapi import APIRouter, Depends, HTTPException
from app.core.dependencies import get_current_user
from app.services.rag_service import RAGService

router = APIRouter(prefix="/admin")


@router.post("/ingest")
def ingest_documents(user=Depends(get_current_user)):
    if user.get("role") != "admin":
        raise HTTPException(status_code=403, detail="Admin only")

    client_id = user["client_id"]
    rag = RAGService(client_id)
    rag.ingest_documents()

    return {"status": f"Documents ingested for client {client_id}"}
