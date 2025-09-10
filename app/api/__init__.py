from fastapi import APIRouter
from .chat_route import router as chat_router
from .auth_route import router as auth_router


api_router = APIRouter()

api_router.include_router(chat_router)
api_router.include_router(auth_router)

