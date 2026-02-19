import os

GANACHE_URL = "http://127.0.0.1:7545"
ACCOUNT_ADDRESS = "0x6065652AdECAc5Aa814e2cbB0C5503F22F7E543E"
PRIVATE_KEY = "0x0aa09ec2d83b15c99d2bea5d584691e2a8f1d1c961f21ffe45cfd355faf3f68e"

MODEL_DIR = "models"
UPLOAD_FOLDER = "uploads"
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'csv'}

SECRET_KEY = "your-secret-key-change-this-in-production"
DATABASE_PATH = "users.db"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

CONTRACT_ADDRESS = None
CONTRACT_ABI = None