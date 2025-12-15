-- Create the database if it doesn't exist
CREATE DATABASE IF NOT EXISTS football_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE football_db;
-- Table for custom User model (core_user) - No dependencies
CREATE TABLE IF NOT EXISTS core_user (
id BIGINT AUTO_INCREMENT PRIMARY KEY,
password VARCHAR(128) NOT NULL,
last_login DATETIME(6) DEFAULT NULL,
is_superuser TINYINT(1) NOT NULL,
username VARCHAR(150) NOT NULL UNIQUE,
first_name VARCHAR(150) NOT NULL,
last_name VARCHAR(150) NOT NULL,
email VARCHAR(254) NOT NULL,
is_staff TINYINT(1) NOT NULL,
is_active TINYINT(1) NOT NULL,
date_joined DATETIME(6) NOT NULL,
role VARCHAR(20) NOT NULL DEFAULT 'player'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
-- Table for Club model - References core_user
CREATE TABLE IF NOT EXISTS core_club (
id BIGINT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(255) NOT NULL,
location VARCHAR(255) NOT NULL,
league VARCHAR(100) NOT NULL,
founded_year INT UNSIGNED NOT NULL,
manager_name VARCHAR(255) NOT NULL,
created_at DATETIME(6) NOT NULL,
user_id BIGINT UNIQUE DEFAULT NULL,
FOREIGN KEY (user_id) REFERENCES core_user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
-- Table for Player model - References core_club and core_user
CREATE TABLE IF NOT EXISTS core_player (
id BIGINT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(255) NOT NULL,
position VARCHAR(100) NOT NULL,
age INT UNSIGNED NOT NULL,
stats LONGTEXT NOT NULL,  -- JSON field
contract_status VARCHAR(100) NOT NULL DEFAULT 'Active',
profile_image VARCHAR(100) DEFAULT NULL,
created_at DATETIME(6) NOT NULL,
club_id BIGINT DEFAULT NULL,
user_id BIGINT UNIQUE DEFAULT NULL,
FOREIGN KEY (club_id) REFERENCES core_club(id) ON DELETE SET NULL,
FOREIGN KEY (user_id) REFERENCES core_user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
-- Table for Agent model - References core_user
CREATE TABLE IF NOT EXISTS core_agent (
id BIGINT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(255) NOT NULL,
contact_email VARCHAR(254) NOT NULL,
phone VARCHAR(20) DEFAULT NULL,
license_number VARCHAR(100) NOT NULL,
experience_years INT UNSIGNED NOT NULL DEFAULT 0,
created_at DATETIME(6) NOT NULL,
user_id BIGINT UNIQUE DEFAULT NULL,
FOREIGN KEY (user_id) REFERENCES core_user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
-- Table for Assignment model - References core_agent and core_player
CREATE TABLE IF NOT EXISTS core_assignment (
id BIGINT AUTO_INCREMENT PRIMARY KEY,
start_date DATE NOT NULL,
end_date DATE DEFAULT NULL,
notes LONGTEXT DEFAULT NULL,
created_at DATETIME(6) NOT NULL,
agent_id BIGINT NOT NULL,
player_id BIGINT NOT NULL,
FOREIGN KEY (agent_id) REFERENCES core_agent(id) ON DELETE CASCADE,
FOREIGN KEY (player_id) REFERENCES core_player(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
-- Additional Django auth tables (groups, permissions) if needed, but minimal for custom user
CREATE TABLE IF NOT EXISTS auth_group (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(150) NOT NULL UNIQUE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
CREATE TABLE IF NOT EXISTS auth_group_permissions (
id BIGINT AUTO_INCREMENT PRIMARY KEY,
group_id INT NOT NULL,
permission_id INT NOT NULL,
UNIQUE KEY (group_id, permission_id),
FOREIGN KEY (group_id) REFERENCES auth_group(id) ON DELETE CASCADE,
FOREIGN KEY (permission_id) REFERENCES auth_permission(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
CREATE TABLE IF NOT EXISTS auth_permission (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(255) NOT NULL,
content_type_id INT NOT NULL,
codename VARCHAR(100) NOT NULL,
UNIQUE KEY (content_type_id, codename),
FOREIGN KEY (content_type_id) REFERENCES django_content_type(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
CREATE TABLE IF NOT EXISTS core_user_groups (
id BIGINT AUTO_INCREMENT PRIMARY KEY,
user_id BIGINT NOT NULL,
group_id INT NOT NULL,
UNIQUE KEY (user_id, group_id),
FOREIGN KEY (user_id) REFERENCES core_user(id) ON DELETE CASCADE,
FOREIGN KEY (group_id) REFERENCES auth_group(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
CREATE TABLE IF NOT EXISTS core_user_user_permissions (
id BIGINT AUTO_INCREMENT PRIMARY KEY,
user_id BIGINT NOT NULL,
permission_id INT NOT NULL,
UNIQUE KEY (user_id, permission_id),
FOREIGN KEY (user_id) REFERENCES core_user(id) ON DELETE CASCADE,
FOREIGN KEY (permission_id) REFERENCES auth_permission(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
-- Django content types and migrations tables (required for admin and permissions)
CREATE TABLE IF NOT EXISTS django_content_type (
id INT AUTO_INCREMENT PRIMARY KEY,
app_label VARCHAR(100) NOT NULL,
model VARCHAR(100) NOT NULL,
UNIQUE KEY (app_label, model)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
CREATE TABLE IF NOT EXISTS django_migrations (
id BIGINT AUTO_INCREMENT PRIMARY KEY,
app VARCHAR(255) NOT NULL,
name VARCHAR(255) NOT NULL,
applied DATETIME(6) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
CREATE TABLE IF NOT EXISTS django_admin_log (
id INT AUTO_INCREMENT PRIMARY KEY,
action_time DATETIME(6) NOT NULL,
object_id LONGTEXT DEFAULT NULL,
object_repr VARCHAR(200) NOT NULL,
action_flag SMALLINT UNSIGNED NOT NULL,
change_message LONGTEXT NOT NULL,
content_type_id INT DEFAULT NULL,
user_id BIGINT NOT NULL,
FOREIGN KEY (content_type_id) REFERENCES django_content_type(id) ON DELETE CASCADE,
FOREIGN KEY (user_id) REFERENCES core_user(id) ON DELETE CASCADE
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
CREATE TABLE IF NOT EXISTS django_session (
session_key VARCHAR(40) NOT NULL PRIMARY KEY,
session_data LONGTEXT NOT NULL,
expire_date DATETIME(6) NOT NULL,
INDEX (expire_date)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
-- Insert initial content types and permissions if needed (usually handled by Django migrate)
-- For manual setup, run python manage.py migrate after this script to populate them.