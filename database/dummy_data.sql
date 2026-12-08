-- dummy_data.sql
-- Sample data for College ERP Admission Module testing

-- Clear existing data if needed (cascade handles relations)
-- TRUNCATE TABLE users CASCADE;

-- 1. Insert Users (Simulating Auth Service)
-- Admin
INSERT INTO users (id, email, role) 
VALUES ('11111111-1111-1111-1111-111111111111', 'admin@college.edu', 'admin');

-- Students
INSERT INTO users (id, email, role) 
VALUES ('22222222-2222-2222-2222-222222222222', 'john.doe@example.com', 'student'),
       ('33333333-3333-3333-3333-333333333333', 'jane.smith@example.com', 'student'),
       ('44444444-4444-4444-4444-444444444444', 'bob.wilson@example.com', 'student');

-- 2. Insert Academic Years
INSERT INTO academic_years (year, is_active) 
VALUES ('2023-2024', false),
       ('2024-2025', true);

-- 3. Insert Courses
INSERT INTO courses (course_code, course_name, department, total_seats, fee_amount)
VALUES ('BTECH-CS', 'B.Tech Computer Science', 'Engineering', 120, 150000.00),
       ('BBA-GEN', 'Bachelor of Business Administration', 'Management', 60, 80000.00),
       ('BSC-PHY', 'B.Sc Physics', 'Science', 40, 45000.00);

-- 4. Insert Applicants
INSERT INTO applicants (id, user_id, phone_number)
VALUES (1, '22222222-2222-2222-2222-222222222222', '9876543210'),
       (2, '33333333-3333-3333-3333-333333333333', '9876543211'),
       (3, '44444444-4444-4444-4444-444444444444', '9876543212');

-- Set internal sequence for applicants
SELECT setval('applicants_id_seq', 3);

-- 5. Insert Personal Details
INSERT INTO personal_details (applicant_id, full_name, date_of_birth, gender, category, current_address, permanent_address, hostel_required)
VALUES (1, 'John Doe', '2005-05-15', 'Male', 'General', '123 Main St, City', '123 Main St, City', true),
       (2, 'Jane Smith', '2004-09-22', 'Female', 'OBC', '456 Park Ave, Town', '456 Park Ave, Town', false),
       (3, 'Bob Wilson', '2005-01-10', 'Male', 'SC', '789 Elm St, Village', '789 Elm St, Village', true);

-- 6. Insert Educational Details
INSERT INTO educational_details (applicant_id, tenth_board, tenth_percentage, tenth_year, twelfth_board, twelfth_percentage, twelfth_year, stream)
VALUES (1, 'CBSE', 92.5, 2021, 'CBSE', 94.0, 2023, 'Science'),
       (2, 'ICSE', 88.0, 2020, 'State Board', 89.5, 2022, 'Commerce'),
       (3, 'State Board', 85.0, 2021, 'State Board', 82.0, 2023, 'Science');

-- 7. Insert Applications
-- John: Fully approved, fee paid, enrolled
INSERT INTO applications (id, applicant_id, course_id, academic_year_id, application_number, status, submitted_at)
VALUES (1, 1, 1, 2, 'APP-2024-0001', 'Enrollment Generated', '2024-03-01 10:00:00');

-- Jane: Submitted, under review
INSERT INTO applications (id, applicant_id, course_id, academic_year_id, application_number, status, submitted_at)
VALUES (2, 2, 2, 2, 'APP-2024-0002', 'Under Review', '2024-03-05 14:30:00');

-- Bob: Initiated (draft)
INSERT INTO applications (id, applicant_id, course_id, academic_year_id, application_number, status)
VALUES (3, 3, 1, 2, 'APP-2024-0003', 'Initiated');

SELECT setval('applications_id_seq', 3);

-- 8. Insert Document Uploads
INSERT INTO document_uploads (application_id, document_type, file_url, verification_status)
VALUES (1, 'Photo', 'https://storage.college.edu/docs/1/photo.jpg', 'Verified'),
       (1, '12th_Marksheet', 'https://storage.college.edu/docs/1/12th.pdf', 'Verified'),
       (2, 'Photo', 'https://storage.college.edu/docs/2/photo.jpg', 'Pending'),
       (2, '12th_Marksheet', 'https://storage.college.edu/docs/2/12th.pdf', 'Pending');

-- 9. Insert Admin Reviews
INSERT INTO admin_reviews (application_id, admin_user_id, action_taken, comments)
VALUES (1, '11111111-1111-1111-1111-111111111111', 'Approval', 'All documents verified. Eligible for admission.'),
       (2, '11111111-1111-1111-1111-111111111111', 'Verification', 'Documents look okay, waiting for standard processing.');

-- 10. Insert Fee Payments
INSERT INTO fee_payments (application_id, payment_gateway_ref, amount, status, transaction_date)
VALUES (1, 'PAY-TXN-10001', 150000.00, 'Success', '2024-03-10 11:45:00');

-- 11. Insert Enrollments
INSERT INTO enrollments (application_id, enrollment_number, enrollment_date, status)
VALUES (1, 'ENR-24-CS-0001', '2024-03-12', 'Active');
