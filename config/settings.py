from dotenv import load_dotenv
import os

# Load the .env file from the project root
load_dotenv(".env")

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")