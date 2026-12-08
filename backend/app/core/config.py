from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "College ERP Admission & Enrollment Module"
    API_V1_STR: str = "/api/v1"
    
    # Normally read from env variables
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/college_erp"
    
    # Simulated external auth details
    SECRET_KEY: str = "your-super-secret-key-for-jwt-validation"
    ALGORITHM: str = "HS256"

    class Config:
        case_sensitive = True

settings = Settings()
