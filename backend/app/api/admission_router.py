from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from typing import List
import uuid

from app.db.database import get_db
from app.db.models import Application, Applicant, Course, AcademicYear
from app.schemas.all_schemas import ApplicationCreate, ApplicationResponse
from app.core.security import require_student, get_current_user

router = APIRouter(prefix="/admissions", tags=["Admissions"])

@router.post("/", response_model=ApplicationResponse, status_code=status.HTTP_201_CREATED)
async def create_application(
    app_data: ApplicationCreate,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_student)
):
    # Find applicant profile
    result = await db.execute(select(Applicant).where(Applicant.user_id == uuid.UUID(current_user["id"])))
    applicant = result.scalars().first()
    
    if not applicant:
        raise HTTPException(status_code=404, detail="Applicant profile not found. Please complete profile first.")
        
    # Check if application already exists for this course and year
    result = await db.execute(
        select(Application).where(
            Application.applicant_id == applicant.id,
            Application.course_id == app_data.course_id,
            Application.academic_year_id == app_data.academic_year_id
        )
    )
    if result.scalars().first():
        raise HTTPException(status_code=400, detail="Application already submitted for this course and academic year.")
        
    # Generate application number
    app_number = f"APP-{app_data.academic_year_id}-{app_data.course_id}-{applicant.id}"
    
    new_application = Application(
        applicant_id=applicant.id,
        course_id=app_data.course_id,
        academic_year_id=app_data.academic_year_id,
        application_number=app_number,
        status="Initiated"
    )
    
    db.add(new_application)
    await db.commit()
    await db.refresh(new_application)
    
    return new_application

@router.get("/my-applications", response_model=List[ApplicationResponse])
async def get_my_applications(
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_student)
):
    result = await db.execute(select(Applicant).where(Applicant.user_id == uuid.UUID(current_user["id"])))
    applicant = result.scalars().first()
    
    if not applicant:
        return []
        
    result = await db.execute(select(Application).where(Application.applicant_id == applicant.id))
    return result.scalars().all()

@router.put("/{application_id}/submit", response_model=ApplicationResponse)
async def submit_application(
    application_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_student)
):
    result = await db.execute(select(Application).where(Application.id == application_id))
    application = result.scalars().first()
    
    if not application:
        raise HTTPException(status_code=404, detail="Application not found.")
        
    if application.status != "Initiated" and application.status != "Revision Required":
        raise HTTPException(status_code=400, detail="Application cannot be submitted from current state.")
        
    application.status = "Submitted"
    from datetime import datetime
    application.submitted_at = datetime.utcnow()
    
    await db.commit()
    await db.refresh(application)
    
    return application
