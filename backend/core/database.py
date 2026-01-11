"""MongoDB database connection."""
from pymongo import MongoClient
from pymongo.database import Database
from .config import settings

class MongoDB:
    client: MongoClient = None
    db: Database = None

mongodb = MongoDB()

def connect_to_mongo():
    """Create database connection."""
    mongodb.client = MongoClient(settings.MONGO_URL)
    mongodb.db = mongodb.client[settings.DATABASE_NAME]
    print(f"Connected to MongoDB: {settings.DATABASE_NAME}")

def close_mongo_connection():
    """Close database connection."""
    if mongodb.client:
        mongodb.client.close()
        print("Closed MongoDB connection")

def get_database() -> Database:
    """Get database instance."""
    return mongodb.db
