from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="Backend API for managing college admissions and enrollments",
    version="1.0.0"
)

# Allow React frontend to access API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], # In production, this should be restricted
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to College ERP Admission API"}

from app.api import admission_router, document_router, admin_router, payment_integration_router, enrollment_router

app.include_router(admission_router.router, prefix=settings.API_V1_STR)
app.include_router(document_router.router, prefix=settings.API_V1_STR)
app.include_router(admin_router.router, prefix=settings.API_V1_STR)
app.include_router(payment_integration_router.router, prefix=settings.API_V1_STR)
app.include_router(enrollment_router.router, prefix=settings.API_V1_STR)
