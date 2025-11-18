-- XÓA DATABASE CŨ
DROP DATABASE IF EXISTS quiz_system;

-- TẠO DATABASE MỚI
CREATE DATABASE quiz_system;
USE quiz_system;

-- ============================
-- 1. BẢNG USERS
-- ============================
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(100) NOT NULL,
    birthdate DATE,
    role ENUM('student','teacher','admin') NOT NULL,
    approved TINYINT DEFAULT 0,
    is_locked TINYINT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- TẠO SẴN 1 ADMIN
INSERT INTO users (name, email, password, birthdate, role, approved, is_locked)
VALUES ('Administrator', 'admin@gmail.com', 'admin', '2000-01-01', 'admin', 1, 0);


-- ============================
-- 2. BẢNG QUIZZES
-- ============================
CREATE TABLE quizzes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    teacher_id INT NOT NULL,
    title VARCHAR(255) NOT NULL,
    subject VARCHAR(255),
    duration_min INT NOT NULL,
    question_count INT DEFAULT 0,
    is_open TINYINT DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (teacher_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ============================
-- 3. BẢNG QUESTIONS
-- ============================
CREATE TABLE questions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    quiz_id INT,
    teacher_id INT NOT NULL,
    question_text TEXT NOT NULL,
    option_a VARCHAR(255) NOT NULL,
    option_b VARCHAR(255) NOT NULL,
    option_c VARCHAR(255) NOT NULL,
    option_d VARCHAR(255) NOT NULL,
    correct_answer CHAR(1) NOT NULL,
    difficulty ENUM('easy','medium','hard') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (quiz_id) REFERENCES quizzes(id) ON DELETE CASCADE,
    FOREIGN KEY (teacher_id) REFERENCES users(id) ON DELETE CASCADE
);

-- ============================
-- 4. BẢNG SUBMISSIONS
-- ============================
CREATE TABLE submissions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    quiz_id INT NOT NULL,
    score FLOAT NOT NULL,
    correct_count INT NOT NULL,
    total_questions INT NOT NULL,
    submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (quiz_id) REFERENCES quizzes(id) ON DELETE CASCADE
);


-- ============================
-- 5. INDEXES (TỐI ƯU HỆ THỐNG)
-- ============================

CREATE INDEX idx_user_role ON users(role);
CREATE INDEX idx_quiz_teacher ON quizzes(teacher_id);
CREATE INDEX idx_qbank_teacher ON questions(teacher_id);
CREATE INDEX idx_submission_user ON submissions(user_id);
CREATE INDEX idx_submission_quiz ON submissions(quiz_id);

-- ============================
-- DATABASE READY
-- ============================
