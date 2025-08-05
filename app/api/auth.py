from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from app.dependencies.db import get_db
from app.schemas.user import UserCreate, UserOut
from app.models.user import User
from app.services.auth import hash_password, verify_password, create_access_token
from sqlalchemy.future import select

router = APIRouter()

@router.post("/register", response_model=UserOut)
async def register(user_in: UserCreate, db: AsyncSession = Depends(get_db)):
  result = await db. execute(select(User).filter(User.email == user_in.email))
  existing_user = result.scalars().first()

  if existing_user:
    raise HTTPException(status_code=400, detail="Email already registered")
  
  user = User(email=user_in.email, hashed_password=hash_password(user_in.password))

  db.add(user)
  await db.commit()
  await db.refresh(user)

  return user

@router.post("/login")
async def login(user_in: UserCreate, db: AsyncSession = Depends(get_db)):
  result = await db.execute(select(User).filter_by(email=user_in.email))
  user = result.scalar_one_or_none()

  if not user or not verify_password(user_in.password, user.hashed_password):
    raise HTTPException(status_code=400, detail="Invalid credentials")
  
  token = create_access_token(data={"sub": user.email})
  return {"access_token": token, "token_type": "bearer"}
