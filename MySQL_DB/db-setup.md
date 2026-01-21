```sql
-- Create Database
CREATE DATABASE support_db;

-- Use Database
USE support_db;

-- Create Tickets Table
CREATE TABLE tickets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    status VARCHAR(50) DEFAULT 'open',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create user for app
CREATE USER 'support_user'@'localhost' IDENTIFIED BY 'Password123!';
GRANT SELECT, INSERT, UPDATE ON support_db.tickets TO 'support_user'@'localhost';
FLUSH PRIVILEGES;