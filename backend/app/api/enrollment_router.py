from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
import uuid

from app.db.database import get_db
from app.db.models import Application, Enrollment
from app.schemas.all_schemas import EnrollmentResponse
from app.core.security import require_admin, require_student

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])

@router.post("/{application_id}/generate", response_model=EnrollmentResponse)
async def generate_enrollment(
    application_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_admin)
):
    result = await db.execute(select(Application).where(Application.id == application_id))
    application = result.scalars().first()
    
    if not application:
        raise HTTPException(status_code=404, detail="Application not found")
        
    if application.status != "Fee Paid":
        raise HTTPException(status_code=400, detail="Cannot generate enrollment. Fee not paid.")
        
    # Check if already generated
    result = await db.execute(select(Enrollment).where(Enrollment.application_id == application_id))
    if result.scalars().first():
        raise HTTPException(status_code=400, detail="Enrollment already exists for this application")

    enrollment_number = f"ENR-{application.academic_year_id}-{application.course_id}-{application.id}"
    
    enrollment = Enrollment(
        application_id=application_id,
        enrollment_number=enrollment_number,
        status="Active"
    )
    
    db.add(enrollment)
    application.status = "Enrollment Generated"
    
    await db.commit()
    await db.refresh(enrollment)
    
    return enrollment

@router.get("/{application_id}", response_model=EnrollmentResponse)
async def view_enrollment(
    application_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: dict = Depends(require_student)
):
    result = await db.execute(select(Enrollment).where(Enrollment.application_id == application_id))
    enrollment = result.scalars().first()
    
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not generated yet")
        
    return enrollment
