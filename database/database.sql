-- Create Database
DROP DATABASE scholarship_db;
CREATE DATABASE scholarship_db;

USE scholarship_db;

-- -----------------------------
-- 1️⃣ Admin Table
-- -----------------------------
CREATE TABLE admin (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    password VARCHAR(100)
);

-- Default Admin Insert
INSERT INTO admin (username, password)
VALUES ('admin', 'admin123');


-- -----------------------------
-- 2️⃣  Registration Table
-- -----------------------------
CREATE TABLE registration (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    mobileno VARCHAR(10),
    password VARCHAR(100)
);


-- -----------------------------
-- 3️⃣ Login (Same students table used)
-- -----------------------------
-- NOTE: Login uses students table (no separate table needed)


-- -----------------------------
-- 4️⃣ Application Table
-- -----------------------------
CREATE TABLE applications (
    id INT AUTO_INCREMENT PRIMARY KEY,
    student_id INT,
    name VARCHAR(100),
    email VARCHAR(100),
    mobile VARCHAR(15),
    dob DATE,
    gender VARCHAR(10),
    course VARCHAR(100),
    college VARCHAR(150),
    income INT,
    category VARCHAR(20),
    status VARCHAR(20) DEFAULT 'Pending',

    FOREIGN KEY (student_id) REFERENCES registration(id)
);

INSERT INTO registration (name,email,mobileno,password) VALUES ("gayatri","gayatrisude0@gmail.com","7276828199","Gayu@7576");
INSERT INTO registration (name,email,mobileno,password) VALUES ("jyoti","jyotishinde12357@gmail.com","3245678799","Jyoti@12");

