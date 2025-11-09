"""
Properties API Endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from sqlalchemy import desc, and_
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

from app.config.database import get_db
from app.models.property import Property
from app.models.user import User
from app.utils.auth import get_current_user

router = APIRouter()


# Pydantic schemas
class PropertyResponse(BaseModel):
    id: str
    title: str
    description: Optional[str]
    property_type: Optional[str]
    city: Optional[str]
    state_province: Optional[str]
    country: str
    auction_price: Optional[float]
    estimated_value: Optional[float]
    currency: str
    bedrooms: Optional[int]
    bathrooms: Optional[float]
    square_feet: Optional[int]
    auction_date: Optional[datetime]
    auction_url: Optional[str]
    estimated_roi: Optional[float]
    overall_score: Optional[float]
    images: Optional[dict]

    class Config:
        from_attributes = True


class PropertyListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    properties: List[PropertyResponse]


@router.get("/", response_model=PropertyListResponse)
async def get_properties(
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
    country: Optional[str] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    property_type: Optional[str] = None,
    min_roi: Optional[float] = None,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get list of properties with filtering

    Free tier: Returns top 10 properties
    Basic tier: Returns up to 50 properties
    Pro tier: Unlimited properties
    """
    # Build query
    query = db.query(Property).filter(Property.is_active == True)

    # Apply filters
    if country:
        query = query.filter(Property.country == country.upper())
    if min_price:
        query = query.filter(Property.auction_price >= min_price)
    if max_price:
        query = query.filter(Property.auction_price <= max_price)
    if property_type:
        query = query.filter(Property.property_type == property_type)
    if min_roi:
        query = query.filter(Property.estimated_roi >= min_roi)

    # Order by overall score
    query = query.order_by(desc(Property.overall_score))

    # Apply tier-based limits
    if current_user.subscription_tier == "free":
        limit = 10
    elif current_user.subscription_tier == "basic":
        limit = 50
    else:
        limit = page_size

    # Get total count
    total = query.count()

    # Pagination
    offset = (page - 1) * min(page_size, limit)
    properties = query.offset(offset).limit(min(page_size, limit)).all()

    return {
        "total": total,
        "page": page,
        "page_size": len(properties),
        "properties": properties
    }


@router.get("/top-10", response_model=List[PropertyResponse])
async def get_top_10_properties(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get top 10 properties based on overall score
    Personalized based on user preferences (TODO: implement preferences)
    """
    properties = db.query(Property)\
        .filter(Property.is_active == True)\
        .order_by(desc(Property.overall_score))\
        .limit(10)\
        .all()

    return properties


@router.get("/{property_id}", response_model=PropertyResponse)
async def get_property(
    property_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get single property by ID"""
    property = db.query(Property).filter(Property.id == property_id).first()

    if not property:
        raise HTTPException(status_code=404, detail="Property not found")

    return property


@router.get("/search/advanced")
async def advanced_search(
    # Location filters
    countries: Optional[List[str]] = Query(None),
    cities: Optional[List[str]] = Query(None),

    # Price filters
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,

    # Property filters
    property_types: Optional[List[str]] = Query(None),
    min_bedrooms: Optional[int] = None,
    min_bathrooms: Optional[float] = None,
    min_square_feet: Optional[int] = None,

    # Investment filters
    min_roi: Optional[float] = None,
    max_risk_score: Optional[float] = None,

    # Pagination
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),

    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Advanced property search with multiple filters"""
    query = db.query(Property).filter(Property.is_active == True)

    # Apply filters
    if countries:
        query = query.filter(Property.country.in_([c.upper() for c in countries]))
    if cities:
        query = query.filter(Property.city.in_(cities))
    if min_price:
        query = query.filter(Property.auction_price >= min_price)
    if max_price:
        query = query.filter(Property.auction_price <= max_price)
    if property_types:
        query = query.filter(Property.property_type.in_(property_types))
    if min_bedrooms:
        query = query.filter(Property.bedrooms >= min_bedrooms)
    if min_bathrooms:
        query = query.filter(Property.bathrooms >= min_bathrooms)
    if min_square_feet:
        query = query.filter(Property.square_feet >= min_square_feet)
    if min_roi:
        query = query.filter(Property.estimated_roi >= min_roi)
    if max_risk_score:
        query = query.filter(Property.risk_score <= max_risk_score)

    # Order by score
    query = query.order_by(desc(Property.overall_score))

    # Count and paginate
    total = query.count()
    offset = (page - 1) * page_size
    properties = query.offset(offset).limit(page_size).all()

    return {
        "total": total,
        "page": page,
        "page_size": len(properties),
        "properties": properties
    }
