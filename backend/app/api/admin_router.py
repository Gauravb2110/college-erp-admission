from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from typing import List
import uuid

from app.db.database import get_db
from app.db.models import Application, AdminReview, DocumentUpload
from app.schemas.all_schemas import ApplicationResponse, AdminReviewCreate, AdminReviewResponse
from app.core.security import require_admin

router = APIRouter(prefix="/admin", tags=["Admin"])

@router.get("/applications", response_model=List[ApplicationResponse])
async def list_all_applications(
    status: str = None,
    course_id: int = None,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_admin)
):
    query = select(Application)
    if status:
        query = query.where(Application.status == status)
    if course_id:
        query = query.where(Application.course_id == course_id)
        
    result = await db.execute(query)
    return result.scalars().all()

@router.post("/applications/{application_id}/review", response_model=AdminReviewResponse)
async def review_application(
    application_id: int,
    review_data: AdminReviewCreate,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_admin)
):
    result = await db.execute(select(Application).where(Application.id == application_id))
    application = result.scalars().first()
    
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
        
    # State mapping based on action taken
    if review_data.action_taken == "Approval":
        application.status = "Fee Pending"
    elif review_data.action_taken == "Rejection":
        application.status = "Rejected"
    elif review_data.action_taken == "Request Revision":
        application.status = "Revision Required"
    elif review_data.action_taken == "Verification":
        application.status = "Under Review"
        
    review = AdminReview(
        application_id=application_id,
        admin_user_id=uuid.UUID(current_user["id"]),
        action_taken=review_data.action_taken,
        comments=review_data.comments
    )
    
    db.add(review)
    await db.commit()
    await db.refresh(review)
    await db.refresh(application)
    
    return review

@router.put("/documents/{document_id}/verify")
async def verify_document(
    document_id: int,
    status: str, # 'Verified' or 'Rejected'
    remarks: str = None,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_admin)
):
    if status not in ['Verified', 'Rejected', 'Pending']:
        raise HTTPException(status_code=400, detail="Invalid status")
        
    result = await db.execute(select(DocumentUpload).where(DocumentUpload.id == document_id))
    doc = result.scalars().first()
    
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
        
    doc.verification_status = status
    if remarks:
        doc.remarks = remarks
        
    await db.commit()
    return {"message": "Document status updated"}
