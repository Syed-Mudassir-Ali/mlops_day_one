import os
from dotenv import load_dotenv

# .env file se environment variables load karo
load_dotenv()

# Basic environment variables read karo
my_name = os.getenv('MY_NAME', 'Default Name')
app_env = os.getenv('APP_ENV', 'development')
secret_key = os.getenv('SECRET_KEY')

print("=== Script 1: Basic Environment Reader ===\n")

print(f"MY_NAME: {my_name}")
print(f"APP_ENV: {app_env}")

if secret_key:
    print(f"SECRET_KEY: {secret_key[:4]}...")  # Sirf first 4 characters dikhao
else:
    print("SECRET_KEY: Not set!")

print("\nAll environment variables from .env:")
print("-" * 40)

# Saare .env variables ko print karo
with open('.env', 'r') as f:
    print(f.read())