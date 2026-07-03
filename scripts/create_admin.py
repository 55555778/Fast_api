
import sys
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parents[1]))


from sqlalchemy import select

from app.core.security import get_password_hash
from app.db.session import SessionLocal
from app.models.user import User

from app.core.config import settings



def main()->None:
    db = SessionLocal()

    try:
        existing_user= db.scalar(
            select(User).where(User.username == settings.admin_username) 
        )

        if existing_user is not None:
            if not existing_user.is_active:
                existing_user.is_active=True
                existing_user.role="admin"
                existing_user.hashed_password=get_password_hash(settings.admin_password)   
                db.commit()

                print("Admin user reactivated")
                return

            print("Admin user already exists")
            return
        
        admin=User(
            username=settings.admin_username,
            email=settings.admin_email,
            hashed_password=get_password_hash(settings.admin_password),
            role="admin"
        )

        db.add(admin)
        db.commit()
        db.refresh(admin)
        print(f"Admin user created successfully with ID: {admin.id}")
    finally:
        db.close()

if __name__ == '__main__':
    main()