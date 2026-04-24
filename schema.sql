CREATE DATABASE IF NOT EXISTS kenyan_language_identifier;
USE kenyan_language_identifier;

CREATE TABLE IF NOT EXISTS language_samples (
    id INT AUTO_INCREMENT PRIMARY KEY,
    text_sample VARCHAR(255) NOT NULL,
    language_label VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS prediction_logs (
    id INT AUTO_INCREMENT PRIMARY KEY,
    input_text VARCHAR(255) NOT NULL,
    predicted_language VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
