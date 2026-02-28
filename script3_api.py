import os
from dotenv import load_dotenv

# .env file se environment variables load karo
load_dotenv()

print("=== Script 3: API Key Validator ===\n")

# API related variables read karo
api_key = os.getenv('API_KEY')
secret_key = os.getenv('SECRET_KEY')
my_name = os.getenv('MY_NAME')

print("API Configuration:")
print("-" * 30)

# API Key check
if api_key:
    print(f"✓ API Key found: {api_key[:4]}...{api_key[-4:] if len(api_key) > 8 else ''}")
    print(f"  Length: {len(api_key)} characters")
    
    # Simple validation
    if len(api_key) >= 8:
        print("  Status: Valid (minimum length satisfied)")
    else:
        print("  Status: Too short (minimum 8 chars required)")
else:
    print("✗ API Key not found!")

# Secret Key check
if secret_key:
    print(f"\n✓ Secret Key found: {'*' * len(secret_key)}")
    print(f"  Length: {len(secret_key)} characters")
    
    # Check if secret key is strong enough
    if len(secret_key) >= 12:
        print("  Status: Strong")
    elif len(secret_key) >= 8:
        print("  Status: Medium")
    else:
        print("  Status: Weak")
else:
    print("\n✗ Secret Key not found!")

# Environment info
print(f"\nEnvironment: {os.getenv('APP_ENV', 'unknown')}")
print(f"User: {my_name or 'Not specified'}")

# Security recommendation
print("\n" + "=" * 40)
print("SECURITY RECOMMENDATIONS:")
print("-" * 40)
if not api_key:
    print("⚠ Set API_KEY in .env file")
if not secret_key or len(secret_key) < 12:
    print("⚠ Use a stronger SECRET_KEY (min 12 characters)")
if my_name == "Default Name" or my_name == "Aapka Naam":
    print("ℹ Update MY_NAME with your actual name")

print("\n✅ Script 3 completed!")