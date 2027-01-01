import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
app_name = os.getenv("APP_NAME")

print("Application:", app_name)

if api_key:
    print("API key loaded successfully")
else:
    print("API key not found")