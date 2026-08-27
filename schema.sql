CREATE DATABASE IF NOT EXISTS tutorconnect CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE tutorconnect;

CREATE TABLE IF NOT EXISTS tutors (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(180) NOT NULL UNIQUE,
    phone VARCHAR(30),
    subject VARCHAR(80) NOT NULL,
    level VARCHAR(50) NOT NULL,
    location VARCHAR(120) NOT NULL,
    availability VARCHAR(180) NOT NULL,
    bio TEXT,
    rating DECIMAL(2,1) DEFAULT 0.0,
    reviews INT DEFAULT 0,
    rate DECIMAL(8,2) DEFAULT 0.0,
    verified BOOLEAN NOT NULL DEFAULT FALSE,
    user_id INT,
    radius_km DECIMAL(6,2) DEFAULT 5,
    languages VARCHAR(80) DEFAULT 'English',
    id_photo VARCHAR(255),
    phone_verified BOOLEAN NOT NULL DEFAULT FALSE,
    lessons_completed INT NOT NULL DEFAULT 0,
    response_minutes INT DEFAULT 60,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS bookings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tutor_id INT NOT NULL,
    student_name VARCHAR(120) NOT NULL,
    student_email VARCHAR(180) NOT NULL,
    booking_date DATE NOT NULL,
    start_time TIME,
    note TEXT,
    status ENUM('pending', 'confirmed', 'declined') NOT NULL DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_booking_tutor FOREIGN KEY (tutor_id) REFERENCES tutors(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS availability (
    id INT AUTO_INCREMENT PRIMARY KEY,
    tutor_id INT NOT NULL,
    slot_date DATE NOT NULL,
    start_time TIME NOT NULL,
    end_time TIME NOT NULL,
    available BOOLEAN NOT NULL DEFAULT TRUE,
    CONSTRAINT fk_availability_tutor FOREIGN KEY (tutor_id) REFERENCES tutors(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS reviews (
    id INT AUTO_INCREMENT PRIMARY KEY,
    booking_id INT NOT NULL UNIQUE,
    tutor_id INT NOT NULL,
    student_email VARCHAR(180) NOT NULL,
    rating TINYINT NOT NULL,
    comment TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_review_rating CHECK (rating BETWEEN 1 AND 5)
);

CREATE TABLE IF NOT EXISTS messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sender_email VARCHAR(180) NOT NULL,
    recipient_email VARCHAR(180) NOT NULL,
    body TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS disputes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    booking_id INT NOT NULL,
    reporter_email VARCHAR(180) NOT NULL,
    description TEXT NOT NULL,
    status ENUM('open', 'resolved') NOT NULL DEFAULT 'open',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(180) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('student', 'parent', 'lecturer', 'admin') NOT NULL,
    verified BOOLEAN NOT NULL DEFAULT TRUE,
    banned BOOLEAN NOT NULL DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT IGNORE INTO tutors (name, email, subject, level, location, availability, bio, rating, reviews, rate, verified) VALUES
('Amara Ndlovu', 'amara@example.com', 'Mathematics', 'University', 'Avondale', 'Weekday evenings', 'Patient, exam-focused mathematics tutor with 6 years of experience.', 4.9, 28, 18, TRUE),
('Daniel Moyo', 'daniel@example.com', 'Physics', 'A Level', 'Borrowdale', 'Weekends', 'I turn difficult concepts into practical, memorable lessons.', 4.8, 21, 20, TRUE),
('Rudo Chikore', 'rudo@example.com', 'English', 'O Level', 'Mount Pleasant', 'Afternoons', 'Build confidence in writing, comprehension and spoken English.', 5.0, 17, 15, TRUE),
('Tafadzwa Ncube', 'tafadzwa@example.com', 'Chemistry', 'University', 'Eastlea', 'Flexible', 'Chemistry made clear through structured practice and feedback.', 4.7, 14, 22, TRUE);
