CREATE TABLE IF NOT EXISTS farmers (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    district TEXT,
    crop TEXT,
    phone TEXT
);

CREATE TABLE IF NOT EXISTS schemes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    scheme_name TEXT,
    benefit TEXT,
    eligibility TEXT
);

CREATE TABLE IF NOT EXISTS feedback (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    farmer_name TEXT,
    feedback TEXT
);

CREATE TABLE IF NOT EXISTS crop_prices (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    crop_name TEXT,
    market TEXT,
    price REAL,
    date TEXT
);

CREATE TABLE IF NOT EXISTS weather_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    district TEXT,
    temperature REAL,
    humidity REAL,
    recorded_at TEXT
);