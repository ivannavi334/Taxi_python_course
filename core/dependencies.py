from core.db import InMemoryDatabase

db_instance = InMemoryDatabase()

def get_db() -> InMemoryDatabase:
    """Возвращает экземпляр InMemoryDatabase"""
    return db_instance