import os
from dotenv import load_dotenv

# .env file se environment variables load karo
load_dotenv()

print("=== Script 2: Database Configuration Reader ===\n")

# Database related variables read karo
db_url = os.getenv('DATABASE_URL')
db_name = os.getenv('DB_NAME', 'default_db')  # Default value with fallback
db_user = os.getenv('DB_USER', 'root')
db_password = os.getenv('DB_PASSWORD')

print("Database Configuration:")
print("-" * 30)
print(f"Database URL: {db_url if db_url else 'Not configured'}")

# Database URL parse karo (agar hai to)
if db_url and ':' in db_url:
    try:
        host_port, db = db_url.split('/')
        host = host_port.split(':')[0]
        port = host_port.split(':')[1] if ':' in host_port else '5432'
        print(f"Host: {host}")
        print(f"Port: {port}")
        print(f"Database: {db}")
    except:
        print("Could not parse database URL")

print(f"DB Name (explicit): {db_name}")
print(f"DB User: {db_user}")

if db_password:
    print(f"DB Password: {'*' * len(db_password)} (hidden)")
else:
    print("DB Password: Not set")

# Connection string simulate karo
if db_url:
    print("\n✓ Database connection string found!")
else:
    print("\n✗ Using default database configuration")
    
    # Agar DATABASE_URL nahi hai to components se build karo
    if db_name and db_user:
        print(f"  Would connect to: {db_user}@{db_name}")