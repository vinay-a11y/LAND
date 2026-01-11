"""Authentication endpoints."""
from fastapi import APIRouter, HTTPException, status, Depends
from backend.modules.auth.models import UserCreate, UserLogin, Token, UserResponse
from backend.modules.auth.service import AuthService
from backend.core.security import create_access_token
from backend.api.deps import get_current_user

router = APIRouter()

def get_service():
    return AuthService()

@router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate):
    """
    Register a new user.
    """
    try:
        auth_service = get_service()
        user = auth_service.create_user(user_data)
        access_token = create_access_token(data={"sub": user.id, "role": user.role})
        return Token(access_token=access_token, user=user)
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

@router.post("/login", response_model=Token)
async def login(credentials: UserLogin):
    """
    Login with email and password.
    """
    auth_service = get_service()
    user_doc = auth_service.authenticate_user(credentials.email, credentials.password)
    if not user_doc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )
    
    user = UserResponse(
        id=user_doc['id'],
        email=user_doc['email'],
        full_name=user_doc['full_name'],
        role=user_doc['role'],
        created_at=user_doc['created_at']
    )
    
    access_token = create_access_token(data={"sub": user.id, "role": user.role})
    return Token(access_token=access_token, user=user)

@router.get("/me", response_model=UserResponse)
async def get_current_user_info(user: UserResponse = Depends(get_current_user)):
    """
    Get current user information.
    """
    return user
