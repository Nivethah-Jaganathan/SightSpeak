from dotenv import load_dotenv
import os

# Load environment variables from the .env file
load_dotenv()

# Check if the environment variable is loaded
api_key = os.getenv("OPENAI_API_KEY")

if api_key is None:
    print("API key is not loaded.")
else:
    # print(f"API Key loaded: {api_key}")
    print("API Key loaded successfully!")


"""
FILE: API_Test.py
PURPOSE: This script verifies that the Python environment can access 
the .env file and retrieve the OpenAI API key before launching SightSpeak.
"""