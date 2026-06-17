# migrate_title.py
from sqlalchemy import text
from app import app, db

def add_title_column():
    with app.app_context():
        try:
            # Use text() for raw SQL in SQLAlchemy 2.0
            db.session.execute(text("ALTER TABLE check_history ADD COLUMN title TEXT"))
            db.session.commit()
            print("✅ Title column added successfully")
        except Exception as e:
            if "duplicate column name" in str(e).lower() or "already exists" in str(e).lower():
                print("⚠️ Title column already exists – nothing to do")
            else:
                print(f"❌ Error: {e}")

if __name__ == "__main__":
    add_title_column()