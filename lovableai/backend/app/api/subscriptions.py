"""
Subscriptions API Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel

from app.config.database import get_db
from app.models.user import User
from app.utils.auth import get_current_user

router = APIRouter()


class SubscriptionResponse(BaseModel):
    tier: str
    status: str


@router.get("/", response_model=SubscriptionResponse)
async def get_subscription(current_user: User = Depends(get_current_user)):
    """Get current user subscription"""
    return {
        "tier": current_user.subscription_tier,
        "status": "active" if current_user.is_active else "inactive"
    }


@router.post("/create-checkout-session")
async def create_checkout_session(
    tier: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Create Stripe checkout session
    TODO: Implement Stripe integration
    """
    if tier not in ["basic", "pro"]:
        raise HTTPException(status_code=400, detail="Invalid subscription tier")

    # TODO: Implement Stripe checkout session creation
    return {
        "message": "Stripe integration coming soon",
        "tier": tier
    }
