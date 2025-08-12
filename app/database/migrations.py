SCHEMA = """

CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT UNIQUE,
    password TEXT,
    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now'))
);

CREATE TABLE IF NOT EXISTS company_profiles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    ruc TEXT,
    social_reason TEXT,
    legal_situation TEXT,
    constitution_date INTEGER,
    company_type TEXT,
    country TEXT,
    city TEXT,
    region TEXT,
    province TEXT,
    canton TEXT,
    main_economic_activity TEXT,
    suscripted_capital NUMERIC,
    supercias_compliant INTEGER,
    sri_compliant INTEGER,
    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now')),
    FOREIGN KEY(user_id) REFERENCES users(id)
);

CREATE TABLE IF NOT EXISTS proposal_profiles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    licitation_id INTEGER,
    company_id INTEGER,
    path TEXT,
    is_ruc_registered INTEGER,
    is_sercop_registered INTEGER,
    is_supercias_enabled INTEGER,
    has_sercop_experience INTEGER,
    agrees_conditions INTEGER,
    has_materials INTEGER,
    has_teams INTEGER,
    has_certs INTEGER,
    within_budget INTEGER,
    finantial_solvence INTEGER,
    within_location INTEGER,
    agrees_advances INTEGER,

    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now'))
);

CREATE TABLE IF NOT EXISTS licitation_profiles (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    entity TEXT,
    modality TEXT,

    code TEXT,
    status TEXT,
    object TEXT,
    reference_budget NUMERIC,
    country TEXT,
    province TEXT,
    city TEXT,
    canton TEXT,
    address TEXT,
    responsible_name TEXT,
    responsible_email TEXT,
    reference_link TEXT,

    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now'))
);

CREATE TABLE IF NOT EXISTS licitation_dates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    licitation_id INTEGER,
    
    name TEXT,
    start_date INTEGER,
    end_date INTEGER,


    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now')),
    
    FOREIGN KEY(licitation_id) REFERENCES licitation_profiles(id)
);
CREATE TABLE IF NOT EXISTS licitation_products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    licitation_id INTEGER,
    
    name TEXT,
    product_code TEXT,
    description TEXT,
    measure_unit TEXT,
    amount NUMERIC,
    price NUMERIC,
    subtotal NUMERIC,

    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now')),
    
    FOREIGN KEY(licitation_id) REFERENCES licitation_profiles(id)
);


CREATE TABLE IF NOT EXISTS licitation_requirements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    licitation_id INTEGER,
    
    name TEXT,
    description TEXT,
    type TEXT,
    

    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now')),
    
    FOREIGN KEY(licitation_id) REFERENCES licitation_profiles(id)
);


CREATE TABLE IF NOT EXISTS licitation_files (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    licitation_id INTEGER,
    
    path TEXT,
    vector_db_filter TEXT,

    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now')),
    
    FOREIGN KEY(licitation_id) REFERENCES licitation_profiles(id)
);


CREATE TABLE IF NOT EXISTS proposal_licitation_requirements (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    licitation_requirement_id INTEGER,
    proposal_id INTEGER,

    status TEXT,
    suggestion TEXT,

    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now')),
    
    FOREIGN KEY(licitation_requirement_id) REFERENCES licitation_requirements(id),
    FOREIGN KEY(proposal_id) REFERENCES proposal_profiles(id)
);

CREATE TABLE IF NOT EXISTS SUPERCIAS_scraping_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ruc TEXT,
    data TEXT,
    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now')),
    
    FOREIGN KEY(ruc) REFERENCES company_profiles(ruc)
);
CREATE TABLE IF NOT EXISTS SERCOP_scraping_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ruc TEXT,
    data TEXT,
    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now')),
    
    FOREIGN KEY(ruc) REFERENCES SUPERCIAS_scraping_data(ruc)
);

CREATE TABLE IF NOT EXISTS SERCOP_providers_scraping_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    ruc TEXT,
    data TEXT,
    created_at INTEGER not null default (strftime('%s','now')),
    updated_at INTEGER not null default (strftime('%s','now')),
    
    FOREIGN KEY(ruc) REFERENCES SUPERCIAS_scraping_data(ruc)
);


"""


