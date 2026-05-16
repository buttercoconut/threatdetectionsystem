import asyncio
from ..models.user import User

class UserService:
    def __init__(self):
        self.users = []

    async def create_user(self, username: str, password: str, role: str):
        # In production hash password
        user = User(id=len(self.users)+1, username=username, hashed_password=password, role=role)
        self.users.append(user)
        return user

    async def get_all_users(self):
        return self.users
