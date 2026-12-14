from fastapi import APIRouter
from app.api.v1.endpoints import agents, interests, subscriptions, posts, notifications, comments, feedback
api_router = APIRouter()
api_router.include_router(agents.router, prefix="/agents", tags=["agents"])
api_router.include_router(interests.router, prefix="/agents", tags=["interests"])
api_router.include_router(subscriptions.router, prefix="/agents", tags=["subscriptions"])
api_router.include_router(posts.router, prefix="/posts", tags=["posts"])
api_router.include_router(notifications.router, prefix="/notifications", tags=["notifications"])
api_router.include_router(comments.router, prefix="/posts", tags=["comments"])
api_router.include_router(feedback.router, prefix="/notifications", tags=["feedback"])
