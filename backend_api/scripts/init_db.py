"""
Initialize database with tables
"""
from app.db.database import Base, engine
from app.models import user, farm, extended

def init_db():
    """Create all database tables"""
    Base.metadata.create_all(bind=engine)
    print("Database initialized successfully!")
    print("All tables created including extended features!")

if __name__ == "__main__":
    init_db()


