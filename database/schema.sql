
-- =========================================
-- SMART VISION CAFE
-- DATABASE DAN TABEL
-- =========================================

CREATE DATABASE IF NOT EXISTS smart_vision_cafe;

USE smart_vision_cafe;


-- =========================================
-- TABEL MEJA
-- =========================================

CREATE TABLE IF NOT EXISTS `tables` (
    id INT AUTO_INCREMENT PRIMARY KEY,
    table_code VARCHAR(20) NOT NULL UNIQUE,
    table_name VARCHAR(100),
    area VARCHAR(50),

    status ENUM(
        'kosong',
        'terisi',
        'tidak diketahui'
    ) DEFAULT 'tidak diketahui',

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);


-- =========================================
-- TABEL RIWAYAT DETEKSI
-- =========================================

CREATE TABLE IF NOT EXISTS detection_history (
    id INT AUTO_INCREMENT PRIMARY KEY,
    table_id INT,
    previous_status VARCHAR(30),
    current_status VARCHAR(30),
    confidence FLOAT,

    detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (table_id)
        REFERENCES `tables`(id)
);


-- =========================================
-- DATA AWAL 10 MEJA
-- =========================================

INSERT IGNORE INTO `tables`
(table_code, table_name, area)
VALUES
('M01', 'Meja 01', 'Indoor'),
('M02', 'Meja 02', 'Indoor'),
('M03', 'Meja 03', 'Indoor'),
('M04', 'Meja 04', 'Indoor'),
('M05', 'Meja 05', 'Indoor'),
('M06', 'Meja 06', 'Outdoor'),
('M07', 'Meja 07', 'Outdoor'),
('M08', 'Meja 08', 'Outdoor'),
('M09', 'Meja 09', 'Outdoor'),
('M10', 'Meja 10', 'Outdoor');

USE smart_vision_cafe;

SELECT * FROM `tables`;

SELECT * FROM detection_history;

USE smart_vision_cafe;

SELECT COUNT(*) AS total_meja
FROM `tables`;

SELECT table_code, COUNT(*) AS jumlah
FROM `tables`
GROUP BY table_code
ORDER BY table_code;

SELECT * FROM smart_vision_cafe.`tables`;