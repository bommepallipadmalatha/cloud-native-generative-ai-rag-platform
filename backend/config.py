import os
from dotenv import load_dotenv

load_dotenv()

PROJECT_NAME = "Cloud Native Generative AI RAG Platform"

API_VERSION = "1.0.0"

ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

DEBUG = os.getenv("DEBUG", "True").lower() == "true"