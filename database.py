"""Shared MongoDB connection for EduConnect."""
import os
from threading import Lock

from pymongo import MongoClient
from pymongo.errors import ConfigurationError

_database = None
_lock = Lock()


def get_database():
    """Connect on first use and retry initialization after failed SRV lookups."""
    global _database
    if _database is None:
        with _lock:
            if _database is None:
                uri = os.getenv('MONGO_URI', 'mongodb://127.0.0.1:27017/educonnect').strip()
                if not uri.startswith(('mongodb://', 'mongodb+srv://')):
                    raise ConfigurationError('Invalid MONGO_URI scheme')
                client = MongoClient(uri, serverSelectionTimeoutMS=5000, connectTimeoutMS=5000)
                _database = client.get_default_database(default='educonnect')
    return _database
