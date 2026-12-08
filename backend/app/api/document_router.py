from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List

from app.db.database import get_db
from app.db.models import DocumentUpload, Application
from app.schemas.all_schemas import DocumentUploadCreate, DocumentResponse
from app.core.security import require_student

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/{application_id}", response_model=DocumentResponse)
async def upload_document(
    application_id: int,
    doc_data: DocumentUploadCreate,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_student)
):
    # Verify application exists
    result = await db.execute(select(Application).where(Application.id == application_id))
    application = result.scalars().first()
    
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
        
    doc = DocumentUpload(
        application_id=application_id,
        document_type=doc_data.document_type,
        file_url=doc_data.file_url,
        verification_status="Pending"
    )
    
    db.add(doc)
    await db.commit()
    await db.refresh(doc)
    
    return doc

@router.get("/{application_id}", response_model=List[DocumentResponse])
async def get_documents(
    application_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_student)
):
    result = await db.execute(select(DocumentUpload).where(DocumentUpload.application_id == application_id))
    return result.scalars().all()
