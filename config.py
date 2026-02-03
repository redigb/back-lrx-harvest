import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
    
    # Database
    DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///lrx_harvest.db')
    SQLALCHEMY_DATABASE_URI = DATABASE_URL
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Clerk Authentication
    CLERK_PUBLISHABLE_KEY = os.getenv('CLERK_PUBLISHABLE_KEY')
    CLERK_SECRET_KEY = os.getenv('CLERK_SECRET_KEY')
    CLERK_JWT_PUBLIC_KEY = os.getenv('CLERK_JWT_PUBLIC_KEY')
    
    # Gemini AI
    GEMINI_API_KEY = os.getenv('GEMINI_API_KEY')
    
    # Debug mode
    DEBUG = os.getenv('FLASK_ENV', 'development') == 'development'
    
    # Social Nexus
    MIN_QUALITY_SCORE_FOR_PUBLIC = int(os.getenv('MIN_QUALITY_SCORE_FOR_PUBLIC', '60'))
    
    # Simulated user ID for testing
    TEST_USER_ID = 'user_2test_harvest_2026'