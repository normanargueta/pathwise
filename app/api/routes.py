from fastapi import APIRouter
from .auth import router as auth_router
from .courses import router as courses_router
from .users import router as users_router

router = APIRouter()
router.include_router(auth_router, prefix="/auth", tags=["auth"])
router.include_router(courses_router, prefix="/courses", tags=["courses"])
router.include_router(users_router, prefix="/users", tags=["users"])

@router.get("/health")
async def health_check():
    return {"status": "ok"}
