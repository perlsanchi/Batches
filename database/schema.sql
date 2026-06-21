CREATE TABLE IF NOT EXISTS customer_master (
    user_id INTEGER PRIMARY KEY,
    customer_name TEXT,
    email TEXT
);

CREATE TABLE IF NOT EXISTS staging_table (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    subject TEXT,
    body TEXT,
    customer_name TEXT,
    email TEXT,
    process_status TEXT
);

CREATE TABLE IF NOT EXISTS nsm_table (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    staging_id INTEGER,
    email TEXT,
    notification_status TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);