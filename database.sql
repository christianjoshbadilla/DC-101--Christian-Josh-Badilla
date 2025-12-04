CREATE DATABASE contact_directory; USE contact_directory;
CREATE TABLE contacts(
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100),
phone VARCHAR(50),
email VARCHAR(100),
group_name VARCHAR(50)
);
INSERT INTO contacts(name,phone,email,group_name) VALUES
('John Doe','09123456789','john@gmail.com','Friends');