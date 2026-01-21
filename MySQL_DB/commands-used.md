🔹 System & Package Management
1️⃣ Update package metadata
sudo dnf update -y


Why: Ensures the system package list is up to date before installing software.

2️⃣ Install MySQL Server
sudo dnf install mysql-community-server -y


Why: Installs the MySQL database server required to host the application database.

✅ Successfully installed (final working install)

🔹 MySQL Service Management (systemd)
3️⃣ Start MySQL service
sudo systemctl start mysqld


Why: Starts the MySQL database service on the EC2 instance.

4️⃣ Enable MySQL to start on boot
sudo systemctl enable mysqld


Why: Ensures MySQL starts automatically after system reboots.

5️⃣ Check MySQL service status
sudo systemctl status mysqld


Why: Verifies that MySQL is running and operational.

✅ Service confirmed running (screenshot-worthy)

🔹 MySQL Secure Configuration
6️⃣ Run MySQL security hardening
sudo mysql_secure_installation


Why: Secures MySQL by removing anonymous users, disabling remote root login, and deleting test databases.

🔹 MySQL Login & Database Setup
7️⃣ Login to MySQL as root
sudo mysql -u root -p


Why: Accesses MySQL with administrative privileges for database and user management.

8️⃣ Create application database
CREATE DATABASE support_db;


Why: Creates a dedicated database for the support ticket application.

9️⃣ Use the database
USE support_db;


Why: Selects the database so tables can be created inside it.

🔟 Create tickets table
CREATE TABLE tickets (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    status VARCHAR(50) DEFAULT 'open',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


Why: Stores support tickets with timestamps and status tracking.

🔹 MySQL User & Permissions (Admin Actions)
1️⃣1️⃣ Create limited database user
CREATE USER 'support_user'@'localhost' IDENTIFIED BY 'StrongPassword';


Why: Creates a non-admin user for application access following least-privilege security.

1️⃣2️⃣ Grant permissions to user
GRANT SELECT, INSERT ON support_db.tickets TO 'support_user'@'localhost';


Why: Allows the app user to read and add tickets but not perform admin actions.

1️⃣3️⃣ Apply permission changes
FLUSH PRIVILEGES;


Why: Forces MySQL to reload user permission settings immediately.

🔹 Permission Testing / Failure Simulation
1️⃣4️⃣ Revoke INSERT permission (intentional break)
REVOKE INSERT ON support_db.tickets FROM 'support_user'@'localhost';


Why: Simulates a real-world permission issue causing application failure.

✅ This caused MySQL Error 1045 / permission failure in Python

1️⃣5️⃣ Grant permission back (fix)
GRANT INSERT ON support_db.tickets TO 'support_user'@'localhost';
FLUSH PRIVILEGES;


Why: Restores application functionality after troubleshooting.

🔹 Exit MySQL
1️⃣6️⃣ Exit MySQL shell
exit;


Why: Returns from MySQL to Linux bash shell.

🔹 Python Application Execution
1️⃣7️⃣ Run Python application
python3 app.py


Why: Executes the Python script to connect to MySQL, insert data, and retrieve tickets.

✅ Final successful run showing ticket records (important screenshot)

🔹 Linux Editor Usage
1️⃣8️⃣ Create / edit Python file
vi app.py


Why: Used to write and modify the Python database connection script.

🔹 Project Verification Command (Optional)
1️⃣9️⃣ List project files
ls


Why: Verifies presence of application files and screenshots before committing to GitHub.