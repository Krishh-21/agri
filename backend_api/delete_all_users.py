"""
Script to delete all users from the database
"""
from app.db.database import SessionLocal
from app.models.user import User

def delete_all_users():
    db = SessionLocal()
    try:
        # Get all users
        users = db.query(User).all()
        count = len(users)
        
        if count == 0:
            print("No users found in database.")
            return
        
        print(f"Found {count} user(s) to delete:")
        for user in users:
            print(f"  - ID: {user.id}, Username: {user.username}, Email: {user.email}")
        
        # Delete all users
        db.query(User).delete()
        db.commit()
        
        print(f"\n✓ Successfully deleted {count} user(s) from the database.")
    except Exception as e:
        db.rollback()
        print(f"✕ Error deleting users: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    print("Deleting all users from database...")
    delete_all_users()



