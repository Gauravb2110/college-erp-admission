-- schema.sql
-- College ERP Admission Module PostgreSQL Schema

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Enum Definitions
CREATE TYPE user_role AS ENUM ('student', 'admin');
CREATE TYPE application_status AS ENUM (
    'Initiated', 
    'Submitted', 
    'Under Review', 
    'Revision Required', 
    'Approved', 
    'Rejected', 
    'Fee Pending', 
    'Fee Paid', 
    'Enrollment Generated'
);
CREATE TYPE document_status AS ENUM ('Pending', 'Verified', 'Rejected');
CREATE TYPE payment_status AS ENUM ('Pending', 'Success', 'Failed');
CREATE TYPE enrollment_status AS ENUM ('Active', 'Cancelled', 'Graduated');

-- Users Table (Simulating Auth Service Reference)
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    role user_role NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Academic Years Table
CREATE TABLE academic_years (
    id SERIAL PRIMARY KEY,
    year VARCHAR(20) NOT NULL UNIQUE, -- e.g. "2024-2025"
    is_active BOOLEAN DEFAULT false
);

-- Courses Table
CREATE TABLE courses (
    id SERIAL PRIMARY KEY,
    course_code VARCHAR(20) UNIQUE NOT NULL,
    course_name VARCHAR(100) NOT NULL,
    department VARCHAR(100) NOT NULL,
    total_seats INTEGER NOT NULL CHECK (total_seats > 0),
    fee_amount DECIMAL(10, 2) NOT NULL CHECK (fee_amount >= 0)
);

-- Applicants Table
CREATE TABLE applicants (
    id SERIAL PRIMARY KEY,
    user_id UUID NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    phone_number VARCHAR(15),
    is_active BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(user_id)
);

-- Personal Details Table
CREATE TABLE personal_details (
    id SERIAL PRIMARY KEY,
    applicant_id INTEGER NOT NULL REFERENCES applicants(id) ON DELETE CASCADE,
    full_name VARCHAR(150) NOT NULL,
    date_of_birth DATE NOT NULL,
    gender VARCHAR(20) NOT NULL,
    category VARCHAR(50) NOT NULL,
    nationality VARCHAR(50) DEFAULT 'Indian',
    current_address TEXT NOT NULL,
    permanent_address TEXT NOT NULL,
    hostel_required BOOLEAN DEFAULT false,
    UNIQUE(applicant_id)
);

-- Educational Details Table
CREATE TABLE educational_details (
    id SERIAL PRIMARY KEY,
    applicant_id INTEGER NOT NULL REFERENCES applicants(id) ON DELETE CASCADE,
    tenth_board VARCHAR(100) NOT NULL,
    tenth_percentage DECIMAL(5,2) NOT NULL CHECK (tenth_percentage >= 0 AND tenth_percentage <= 100),
    tenth_year INTEGER NOT NULL,
    twelfth_board VARCHAR(100) NOT NULL,
    twelfth_percentage DECIMAL(5,2) NOT NULL CHECK (twelfth_percentage >= 0 AND twelfth_percentage <= 100),
    twelfth_year INTEGER NOT NULL,
    stream VARCHAR(50) NOT NULL,
    UNIQUE(applicant_id)
);

-- Applications Table
CREATE TABLE applications (
    id SERIAL PRIMARY KEY,
    applicant_id INTEGER NOT NULL REFERENCES applicants(id) ON DELETE CASCADE,
    course_id INTEGER NOT NULL REFERENCES courses(id),
    academic_year_id INTEGER NOT NULL REFERENCES academic_years(id),
    application_number VARCHAR(50) UNIQUE NOT NULL,
    status application_status DEFAULT 'Initiated',
    submitted_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(applicant_id, course_id, academic_year_id)
);

-- Document Uploads Table
CREATE TABLE document_uploads (
    id SERIAL PRIMARY KEY,
    application_id INTEGER NOT NULL REFERENCES applications(id) ON DELETE CASCADE,
    document_type VARCHAR(50) NOT NULL, -- 'Photo', 'Signature', '10th', '12th', 'Category'
    file_url TEXT NOT NULL,
    verification_status document_status DEFAULT 'Pending',
    remarks TEXT,
    uploaded_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Admin Reviews Table
CREATE TABLE admin_reviews (
    id SERIAL PRIMARY KEY,
    application_id INTEGER NOT NULL REFERENCES applications(id) ON DELETE CASCADE,
    admin_user_id UUID NOT NULL REFERENCES users(id),
    action_taken VARCHAR(50) NOT NULL,
    comments TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Fee Payments Table (Reference to external payment service)
CREATE TABLE fee_payments (
    id SERIAL PRIMARY KEY,
    application_id INTEGER NOT NULL REFERENCES applications(id) ON DELETE CASCADE,
    payment_gateway_ref VARCHAR(100) UNIQUE,
    amount DECIMAL(10, 2) NOT NULL,
    status payment_status DEFAULT 'Pending',
    transaction_date TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Enrollments Table
CREATE TABLE enrollments (
    id SERIAL PRIMARY KEY,
    application_id INTEGER NOT NULL REFERENCES applications(id) ON DELETE CASCADE,
    enrollment_number VARCHAR(50) UNIQUE NOT NULL,
    enrollment_date DATE NOT NULL DEFAULT CURRENT_DATE,
    status enrollment_status DEFAULT 'Active',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    UNIQUE(application_id)
);

-- Indexes for performance
CREATE INDEX idx_applications_applicant_id ON applications(applicant_id);
CREATE INDEX idx_applications_course_id ON applications(course_id);
CREATE INDEX idx_applications_status ON applications(status);
CREATE INDEX idx_document_uploads_application_id ON document_uploads(application_id);
CREATE INDEX idx_fee_payments_application_id ON fee_payments(application_id);
CREATE INDEX idx_fee_payments_status ON fee_payments(status);
CREATE INDEX idx_enrollments_enrollment_number ON enrollments(enrollment_number);
