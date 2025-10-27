"""Quick test to verify Gemini API key and available models"""
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")
print(f"API Key found: {api_key[:20]}..." if api_key else "No API key found")

try:
    genai.configure(api_key=api_key)

    print("\nAvailable models:")
    for model in genai.list_models():
        if 'generateContent' in model.supported_generation_methods:
            print(f"  - {model.name}")

    print("\nTesting with gemini-2.0-flash...")
    model = genai.GenerativeModel('gemini-2.0-flash')
    response = model.generate_content("Say 'Hello, I am working!' in one sentence.")
    print(f"Response: {response.text}")
    print("\n[SUCCESS] Gemini API is working!")

except Exception as e:
    print(f"\n[ERROR] {e}")
    print("\nPlease verify your API key at: https://makersuite.google.com/app/apikey")
