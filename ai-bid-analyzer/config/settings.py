# Contents of the file: /ai-bid-analyzer/config/settings.py

import os

class Config:
    """Configuration settings for the AI Bid Analyzer application."""
    
    # API keys and service endpoints
    MPC_SERVER_URL = os.getenv('MPC_SERVER_URL', 'http://localhost:5000')
    RUC_VALIDATION_SERVICE_URL = os.getenv('RUC_VALIDATION_SERVICE_URL', 'https://api.example.com/validate_ruc')
    
    # Logging settings
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    
    # File paths
    INPUT_DATA_PATH = os.getenv('INPUT_DATA_PATH', './data/inputs')
    OUTPUT_DATA_PATH = os.getenv('OUTPUT_DATA_PATH', './data/outputs')
    
    # Other settings
    MAX_UPLOAD_SIZE_MB = int(os.getenv('MAX_UPLOAD_SIZE_MB', 10))  # Maximum file upload size in MB
    SUPPORTED_FILE_TYPES = ['pdf']  # Supported file types for uploads

# Example of how to load the configuration
config = Config()