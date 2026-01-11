"""User authentication service."""
from datetime import datetime
from typing import Optional
from uuid import uuid4
from backend.core.database import get_database
from backend.core.security import get_password_hash, verify_password, create_access_token
from .models import UserCreate, UserResponse

class AuthService:
    def __init__(self):
        self.db = get_database()
        self.collection = self.db['users']
    
    def create_user(self, user_data: UserCreate) -> UserResponse:
        """Create a new user."""
        # Check if user already exists
        existing_user = self.collection.find_one({'email': user_data.email})
        if existing_user:
            raise ValueError('Email already registered')
        
        # Create user document
        user_doc = {
            'id': str(uuid4()),
            'email': user_data.email,
            'hashed_password': get_password_hash(user_data.password),
            'full_name': user_data.full_name,
            'role': user_data.role,
            'created_at': datetime.utcnow(),
            'updated_at': datetime.utcnow()
        }
        
        self.collection.insert_one(user_doc)
        
        return UserResponse(
            id=user_doc['id'],
            email=user_doc['email'],
            full_name=user_doc['full_name'],
            role=user_doc['role'],
            created_at=user_doc['created_at']
        )
    
    def authenticate_user(self, email: str, password: str) -> Optional[dict]:
        """Authenticate user and return user data."""
        user = self.collection.find_one({'email': email})
        if not user:
            return None
        
        if not verify_password(password, user['hashed_password']):
            return None
        
        return user
    
    def get_user_by_id(self, user_id: str) -> Optional[UserResponse]:
        """Get user by ID."""
        user = self.collection.find_one({'id': user_id})
        if not user:
            return None
        
        return UserResponse(
            id=user['id'],
            email=user['email'],
            full_name=user['full_name'],
            role=user['role'],
            created_at=user['created_at']
        )
    
    def get_user_by_email(self, email: str) -> Optional[dict]:
        """Get user by email."""
        return self.collection.find_one({'email': email})
