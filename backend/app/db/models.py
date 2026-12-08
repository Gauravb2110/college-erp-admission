import uuid
from sqlalchemy import Column, Integer, String, Boolean, Float, Date, DateTime, ForeignKey, Text, Enum
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db.database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False)
    role = Column(String(50), nullable=False) # 'student' or 'admin'
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    applicant = relationship("Applicant", back_populates="user", uselist=False, cascade="all, delete-orphan")
    reviews = relationship("AdminReview", back_populates="admin_user")

class AcademicYear(Base):
    __tablename__ = "academic_years"
    id = Column(Integer, primary_key=True, index=True)
    year = Column(String(20), unique=True, nullable=False)
    is_active = Column(Boolean, default=False)

    applications = relationship("Application", back_populates="academic_year")

class Course(Base):
    __tablename__ = "courses"
    id = Column(Integer, primary_key=True, index=True)
    course_code = Column(String(20), unique=True, nullable=False)
    course_name = Column(String(100), nullable=False)
    department = Column(String(100), nullable=False)
    total_seats = Column(Integer, nullable=False)
    fee_amount = Column(Float, nullable=False)

    applications = relationship("Application", back_populates="course")

class Applicant(Base):
    __tablename__ = "applicants"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), unique=True, nullable=False)
    phone_number = Column(String(15))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    user = relationship("User", back_populates="applicant")
    personal_details = relationship("PersonalDetails", back_populates="applicant", uselist=False, cascade="all, delete-orphan")
    educational_details = relationship("EducationalDetails", back_populates="applicant", uselist=False, cascade="all, delete-orphan")
    applications = relationship("Application", back_populates="applicant", cascade="all, delete-orphan")

class PersonalDetails(Base):
    __tablename__ = "personal_details"
    id = Column(Integer, primary_key=True, index=True)
    applicant_id = Column(Integer, ForeignKey("applicants.id", ondelete="CASCADE"), unique=True, nullable=False)
    full_name = Column(String(150), nullable=False)
    date_of_birth = Column(Date, nullable=False)
    gender = Column(String(20), nullable=False)
    category = Column(String(50), nullable=False)
    nationality = Column(String(50), default="Indian")
    current_address = Column(Text, nullable=False)
    permanent_address = Column(Text, nullable=False)
    hostel_required = Column(Boolean, default=False)

    applicant = relationship("Applicant", back_populates="personal_details")

class EducationalDetails(Base):
    __tablename__ = "educational_details"
    id = Column(Integer, primary_key=True, index=True)
    applicant_id = Column(Integer, ForeignKey("applicants.id", ondelete="CASCADE"), unique=True, nullable=False)
    tenth_board = Column(String(100), nullable=False)
    tenth_percentage = Column(Float, nullable=False)
    tenth_year = Column(Integer, nullable=False)
    twelfth_board = Column(String(100), nullable=False)
    twelfth_percentage = Column(Float, nullable=False)
    twelfth_year = Column(Integer, nullable=False)
    stream = Column(String(50), nullable=False)

    applicant = relationship("Applicant", back_populates="educational_details")

class Application(Base):
    __tablename__ = "applications"
    id = Column(Integer, primary_key=True, index=True)
    applicant_id = Column(Integer, ForeignKey("applicants.id", ondelete="CASCADE"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    academic_year_id = Column(Integer, ForeignKey("academic_years.id"), nullable=False)
    application_number = Column(String(50), unique=True, nullable=False)
    status = Column(String(50), default="Initiated") # Enum handled as string simple form
    submitted_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    applicant = relationship("Applicant", back_populates="applications")
    course = relationship("Course", back_populates="applications")
    academic_year = relationship("AcademicYear", back_populates="applications")
    documents = relationship("DocumentUpload", back_populates="application", cascade="all, delete-orphan")
    reviews = relationship("AdminReview", back_populates="application", cascade="all, delete-orphan")
    fee_payment = relationship("FeePayment", back_populates="application", uselist=False, cascade="all, delete-orphan")
    enrollment = relationship("Enrollment", back_populates="application", uselist=False, cascade="all, delete-orphan")

class DocumentUpload(Base):
    __tablename__ = "document_uploads"
    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id", ondelete="CASCADE"), nullable=False)
    document_type = Column(String(50), nullable=False)
    file_url = Column(Text, nullable=False)
    verification_status = Column(String(50), default="Pending")
    remarks = Column(Text)
    uploaded_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    application = relationship("Application", back_populates="documents")

class AdminReview(Base):
    __tablename__ = "admin_reviews"
    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id", ondelete="CASCADE"), nullable=False)
    admin_user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    action_taken = Column(String(50), nullable=False)
    comments = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    application = relationship("Application", back_populates="reviews")
    admin_user = relationship("User", back_populates="reviews")

class FeePayment(Base):
    __tablename__ = "fee_payments"
    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id", ondelete="CASCADE"), unique=True, nullable=False)
    payment_gateway_ref = Column(String(100), unique=True)
    amount = Column(Float, nullable=False)
    status = Column(String(50), default="Pending")
    transaction_date = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())

    application = relationship("Application", back_populates="fee_payment")

class Enrollment(Base):
    __tablename__ = "enrollments"
    id = Column(Integer, primary_key=True, index=True)
    application_id = Column(Integer, ForeignKey("applications.id", ondelete="CASCADE"), unique=True, nullable=False)
    enrollment_number = Column(String(50), unique=True, nullable=False)
    enrollment_date = Column(Date, server_default=func.now())
    status = Column(String(50), default="Active")
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    application = relationship("Application", back_populates="enrollment")
