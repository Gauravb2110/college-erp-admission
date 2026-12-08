from pydantic import BaseModel, EmailStr, Field, UUID4
from typing import Optional, List
from datetime import date, datetime

class UserBase(BaseModel):
    email: EmailStr
    role: str

class CourseResponse(BaseModel):
    id: int
    course_code: str
    course_name: str
    department: str
    total_seats: int
    fee_amount: float
    class Config:
        from_attributes = True

class AcademicYearResponse(BaseModel):
    id: int
    year: str
    is_active: bool
    class Config:
        from_attributes = True

# --- Applicant & Details ---

class PersonalDetailsCreate(BaseModel):
    full_name: str
    date_of_birth: date
    gender: str
    category: str
    nationality: Optional[str] = "Indian"
    current_address: str
    permanent_address: str
    hostel_required: Optional[bool] = False

class EducationalDetailsCreate(BaseModel):
    tenth_board: str
    tenth_percentage: float = Field(..., ge=0, le=100)
    tenth_year: int
    twelfth_board: str
    twelfth_percentage: float = Field(..., ge=0, le=100)
    twelfth_year: int
    stream: str

class ApplicantProfile(BaseModel):
    phone_number: str
    personal_details: PersonalDetailsCreate
    educational_details: EducationalDetailsCreate

class ApplicantResponse(BaseModel):
    id: int
    user_id: UUID4
    phone_number: str
    personal_details: Optional[dict] = None # Will be mapped if needed
    educational_details: Optional[dict] = None # Will be mapped if needed
    
    class Config:
        from_attributes = True

# --- Applications ---

class ApplicationCreate(BaseModel):
    course_id: int
    academic_year_id: int

class ApplicationResponse(BaseModel):
    id: int
    applicant_id: int
    course_id: int
    academic_year_id: int
    application_number: str
    status: str
    submitted_at: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

# --- Documents ---

class DocumentUploadCreate(BaseModel):
    document_type: str
    file_url: str

class DocumentResponse(BaseModel):
    id: int
    application_id: int
    document_type: str
    file_url: str
    verification_status: str
    remarks: Optional[str] = None
    
    class Config:
        from_attributes = True

# --- Admin ---

class AdminReviewCreate(BaseModel):
    action_taken: str # e.g., 'Verification', 'Approval', 'Rejection', 'Request Revision'
    comments: Optional[str] = None

class AdminReviewResponse(BaseModel):
    id: int
    application_id: int
    admin_user_id: UUID4
    action_taken: str
    comments: Optional[str] = None
    created_at: datetime
    
    class Config:
        from_attributes = True

# --- Payment & Enrollment ---

class FeePaymentCreate(BaseModel):
    application_id: int
    payment_gateway_ref: str
    amount: float
    status: str # 'Success', 'Failed'
    transaction_date: datetime

class EnrollmentResponse(BaseModel):
    id: int
    application_id: int
    enrollment_number: str
    enrollment_date: date
    status: str
    
    class Config:
        from_attributes = True
