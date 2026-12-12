CREATE DATABASE IF NOT EXISTS login_system_db
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE login_system_db;

CREATE TABLE IF NOT EXISTS users (
    id_user INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    passw VARCHAR(255) NOT NULL,
    nombre VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS productos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    precio DECIMAL(10, 2) NOT NULL,
    stock INT NOT NULL
);

INSERT IGNORE INTO users (username, passw, nombre)
VALUES ('admin', 'admin123', 'Super admin');

INSERT IGNORE INTO productos (id, nombre, precio, stock)
VALUES
    (1, 'Cuaderno', 45.50, 25),
    (2, 'Lapiz', 8.00, 100),
    (3, 'Mochila', 520.00, 12);
