import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

_client = None


def get_users_collection():
    global _client
    if _client is None:
        _client = MongoClient(os.getenv("MONGO_URI"), serverSelectionTimeoutMS=5000)
    db_name = os.getenv("DB_NAME", "flask_db")
    return _client[db_name]["users"]
