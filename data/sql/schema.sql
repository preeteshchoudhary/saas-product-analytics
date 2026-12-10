-- MySQL 8+ schema for the synthetic SaaS CSV datasets.
-- Import CSVs with headers in the column order below.
-- Load users first, then sessions, subscriptions, ab_tests, features and events.
-- Convert empty subscription end_date fields to SQL NULL.

CREATE TABLE IF NOT EXISTS users (
    user_id CHAR(36) PRIMARY KEY,
    signup_date DATE NOT NULL,
    signup_source VARCHAR(40) NOT NULL,
    plan_type VARCHAR(40) NOT NULL,
    country VARCHAR(8) NOT NULL,
    industry VARCHAR(40) NOT NULL
);

CREATE TABLE IF NOT EXISTS sessions (
    session_id CHAR(36) PRIMARY KEY,
    user_id CHAR(36) NOT NULL,
    start_time DATETIME NOT NULL,
    pages_viewed INT NOT NULL,
    platform VARCHAR(20) NOT NULL,
    end_time DATETIME NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    INDEX idx_sessions_user_time (user_id, start_time)
);

CREATE TABLE IF NOT EXISTS subscriptions (
    subscription_id CHAR(36) PRIMARY KEY,
    user_id CHAR(36) NOT NULL,
    plan VARCHAR(40) NOT NULL,
    start_date DATE NOT NULL,
    end_date DATE NULL,
    mrr DECIMAL(12,2) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    INDEX idx_subscriptions_dates (start_date, end_date)
);

CREATE TABLE IF NOT EXISTS ab_tests (
    user_id CHAR(36) NOT NULL,
    experiment_name VARCHAR(80) NOT NULL,
    variant VARCHAR(20) NOT NULL,
    assigned_date DATE NOT NULL,
    PRIMARY KEY (user_id, experiment_name),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE TABLE IF NOT EXISTS features (
    user_id CHAR(36) NOT NULL,
    feature_name VARCHAR(80) NOT NULL,
    first_used_date DATE NOT NULL,
    times_used_30d INT NOT NULL,
    PRIMARY KEY (user_id, feature_name),
    FOREIGN KEY (user_id) REFERENCES users(user_id)
);

CREATE TABLE IF NOT EXISTS events (
    event_id CHAR(36) PRIMARY KEY,
    user_id CHAR(36) NOT NULL,
    session_id CHAR(36) NOT NULL,
    event_type VARCHAR(40) NOT NULL,
    event_timestamp DATETIME NOT NULL,
    platform VARCHAR(20) NOT NULL,
    FOREIGN KEY (user_id) REFERENCES users(user_id),
    FOREIGN KEY (session_id) REFERENCES sessions(session_id),
    INDEX idx_events_type_user (event_type, user_id),
    INDEX idx_events_timestamp (event_timestamp)
);
