"""
Analytics API Endpoints
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import Dict

from app.config.database import get_db
from app.models.property import Property
from app.models.user import User
from app.utils.auth import get_current_user

router = APIRouter()


@router.get("/dashboard")
async def get_dashboard_analytics(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
) -> Dict:
    """
    Get dashboard analytics
    Pro tier only - TODO: Add tier check
    """
    # Total properties
    total_properties = db.query(func.count(Property.id))\
        .filter(Property.is_active == True)\
        .scalar()

    # Average ROI
    avg_roi = db.query(func.avg(Property.estimated_roi))\
        .filter(Property.is_active == True)\
        .scalar()

    # Properties by country
    properties_by_country = db.query(
        Property.country,
        func.count(Property.id).label('count')
    ).filter(Property.is_active == True)\
     .group_by(Property.country)\
     .all()

    # Average price
    avg_price = db.query(func.avg(Property.auction_price))\
        .filter(Property.is_active == True)\
        .scalar()

    return {
        "total_properties": total_properties,
        "average_roi": float(avg_roi) if avg_roi else 0,
        "average_price": float(avg_price) if avg_price else 0,
        "properties_by_country": [
            {"country": country, "count": count}
            for country, count in properties_by_country
        ]
    }


@router.get("/market-trends")
async def get_market_trends(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get market trends
    Pro tier only - TODO: Add tier check
    """
    # TODO: Implement market trends analysis
    return {
        "message": "Market trends analysis coming soon"
    }
