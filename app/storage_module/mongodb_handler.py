from pymongo import MongoClient
from config.settings import SETTINGS

class MongoDBHandler:
    """Handles connection and insertion into MongoDB."""
    
    def __init__(self):
        try:
            self.client = MongoClient(SETTINGS.MONGO_URI)
            self.db = self.client[SETTINGS.MONGO_DB_NAME]
            self.collection = self.db[SETTINGS.MONGO_COLLECTION]
            print("Successfully connected to MongoDB.")
        except Exception as e:
            print(f"Error connecting to MongoDB: {e}")
            self.client = None

    def insert_data(self, data: dict) -> str:
        """Inserts a single data document into the collection."""
        if not self.client:
            return "DB Connection Failed"
            
        try:
            result = self.collection.insert_one(data)
            return str(result.inserted_id)
        except Exception as e:
            print(f"Error inserting data: {e}")
            return f"Insertion Failed: {e}"

# Global handler instance
DB_HANDLER = MongoDBHandler()