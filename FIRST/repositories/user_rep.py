from FIRST.schemas.user import UserCreateSchema 
from sqlalchemy.orm import Session

class UserRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_user(self, user_data: UserCreateSchema):
        new_user = self.db.User(
            email=user_data.email,
            password=user_data.password,
            uname=user_data.uname
        )
        self.db.add(new_user)
        self.db.commit()
        self.db.refresh(new_user)
        return new_user