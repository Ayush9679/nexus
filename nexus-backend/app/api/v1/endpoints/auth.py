from fastapi import HTTPException, Depends, APIRouter,  status
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db

from app.schemas.user import (
    UserCreate,
    UserLogin,
    UserResponse
)

from app.schemas.token import TokenResponse

from app.api.dependencies import get_current_user
from app.models import User
from app.services.auth import AuthService

from app.core.exceptions import (
    EmailAlreadyExistsError,
    InvalidCredentialsError,
    InactiveUserError
)

router=APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/register",response_model=UserResponse,status_code=status.HTTP_201_CREATED)
async def register(data:UserCreate,db:AsyncSession=Depends(get_db)):
    service=AuthService(db)
    try:
        return await service.register(data)
    except EmailAlreadyExistsError as exc:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(exc)
        ) from exc

@router.post("/login",response_model=TokenResponse,status_code=status.HTTP_200_OK)
async def login(data:UserLogin,db:AsyncSession=Depends(get_db)):
    service=AuthService(db)
    try:
        return await service.login(data)
    except InvalidCredentialsError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc)
        ) from exc
    except InactiveUserError as exc:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=str(exc)
        ) from exc
@router.get(
    "/me",
    response_model=UserResponse
)
async def get_me(
    current_user: User = Depends(get_current_user)
):
    return current_user