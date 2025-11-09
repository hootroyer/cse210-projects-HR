"""
Property Model
"""
from sqlalchemy import Column, String, Integer, Numeric, Boolean, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID, JSONB, ARRAY
from datetime import datetime
import uuid

from app.models.base import Base


class Property(Base):
    __tablename__ = "properties"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    external_id = Column(String(255))
    source = Column(String(100), nullable=False)
    country = Column(String(2), nullable=False, index=True)

    # Basic Info
    title = Column(String(500), nullable=False)
    description = Column(Text)
    property_type = Column(String(50))

    # Location
    address = Column(Text)
    city = Column(String(100))
    state_province = Column(String(100))
    postal_code = Column(String(20))
    latitude = Column(Numeric(10, 8))
    longitude = Column(Numeric(11, 8))

    # Pricing
    auction_price = Column(Numeric(15, 2))
    estimated_value = Column(Numeric(15, 2))
    currency = Column(String(3), default="USD")

    # Property Details
    bedrooms = Column(Integer)
    bathrooms = Column(Numeric(3, 1))
    square_feet = Column(Integer)
    lot_size = Column(Integer)
    year_built = Column(Integer)

    # Auction Details
    auction_date = Column(DateTime, index=True)
    auction_status = Column(String(50))
    auction_url = Column(Text)

    # Calculated Metrics
    estimated_repair_cost = Column(Numeric(15, 2))
    estimated_roi = Column(Numeric(10, 2))
    risk_score = Column(Numeric(5, 2))
    overall_score = Column(Numeric(10, 2), index=True)

    # Media
    images = Column(JSONB)

    # Metadata
    raw_data = Column(JSONB)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    last_scraped = Column(DateTime)
    is_active = Column(Boolean, default=True, nullable=False)

    def __repr__(self):
        return f"<Property {self.title} - {self.city}, {self.country}>"

    @property
    def location_string(self):
        """Get formatted location string"""
        parts = [self.city, self.state_province, self.country]
        return ", ".join(filter(None, parts))
