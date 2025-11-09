# LovableAI - Technical Specification Document

## 1. System Architecture

### 1.1 High-Level Architecture
```
┌─────────────────────────────────────────────────────────────┐
│                        Load Balancer                        │
└─────────────────────────────────────────────────────────────┘
                            │
        ┌───────────────────┼───────────────────┐
        │                   │                   │
┌───────▼────────┐  ┌──────▼───────┐  ┌───────▼────────┐
│   Frontend     │  │   API        │  │   Admin        │
│   (React)      │  │   Gateway    │  │   Dashboard    │
└────────────────┘  └──────┬───────┘  └────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
┌───────▼────────┐ ┌──────▼───────┐ ┌───────▼────────┐
│  Auth Service  │ │  Property    │ │  User Service  │
│                │ │  Service     │ │                │
└───────┬────────┘ └──────┬───────┘ └───────┬────────┘
        │                  │                  │
        └──────────────────┼──────────────────┘
                           │
        ┌──────────────────┼──────────────────┐
        │                  │                  │
┌───────▼────────┐ ┌──────▼───────┐ ┌───────▼────────┐
│   PostgreSQL   │ │    Redis     │ │   S3/Storage   │
│   (Main DB)    │ │   (Cache)    │ │   (Images)     │
└────────────────┘ └──────┬───────┘ └────────────────┘
                          │
                  ┌───────▼────────┐
                  │  Celery        │
                  │  Workers       │
                  │  (Scrapers)    │
                  └────────────────┘
```

### 1.2 Technology Stack

#### Backend
- **Framework**: FastAPI (Python 3.11+)
- **ORM**: SQLAlchemy
- **Database**: PostgreSQL 15+
- **Cache**: Redis 7+
- **Task Queue**: Celery with Redis broker
- **Authentication**: JWT (python-jose)
- **Validation**: Pydantic

#### Frontend
- **Framework**: React 18 with TypeScript
- **State Management**: Redux Toolkit
- **Routing**: React Router v6
- **UI Framework**: Material-UI (MUI)
- **HTTP Client**: Axios
- **Forms**: React Hook Form + Yup

#### Infrastructure
- **Containerization**: Docker + Docker Compose
- **Web Server**: Nginx (reverse proxy)
- **Process Manager**: Gunicorn (production)
- **CI/CD**: GitHub Actions

## 2. Database Schema

### 2.1 Core Tables

#### users
```sql
CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    first_name VARCHAR(100),
    last_name VARCHAR(100),
    subscription_tier VARCHAR(20) DEFAULT 'free',
    stripe_customer_id VARCHAR(100),
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    last_login TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE,
    email_verified BOOLEAN DEFAULT FALSE
);

CREATE INDEX idx_users_email ON users(email);
CREATE INDEX idx_users_subscription ON users(subscription_tier);
```

#### properties
```sql
CREATE TABLE properties (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    external_id VARCHAR(255),
    source VARCHAR(100) NOT NULL,
    country VARCHAR(2) NOT NULL,
    title VARCHAR(500) NOT NULL,
    description TEXT,
    property_type VARCHAR(50),
    address TEXT,
    city VARCHAR(100),
    state_province VARCHAR(100),
    postal_code VARCHAR(20),
    latitude DECIMAL(10, 8),
    longitude DECIMAL(11, 8),

    -- Pricing
    auction_price DECIMAL(15, 2),
    estimated_value DECIMAL(15, 2),
    currency VARCHAR(3) DEFAULT 'USD',

    -- Property Details
    bedrooms INTEGER,
    bathrooms DECIMAL(3, 1),
    square_feet INTEGER,
    lot_size INTEGER,
    year_built INTEGER,

    -- Auction Details
    auction_date TIMESTAMP,
    auction_status VARCHAR(50),
    auction_url TEXT,

    -- Calculated Metrics
    estimated_repair_cost DECIMAL(15, 2),
    estimated_roi DECIMAL(10, 2),
    risk_score DECIMAL(5, 2),
    overall_score DECIMAL(10, 2),

    -- Media
    images JSONB,

    -- Metadata
    raw_data JSONB,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),
    last_scraped TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

CREATE INDEX idx_properties_country ON properties(country);
CREATE INDEX idx_properties_auction_date ON properties(auction_date);
CREATE INDEX idx_properties_overall_score ON properties(overall_score DESC);
CREATE INDEX idx_properties_location ON properties USING GIST (
    ll_to_earth(latitude, longitude)
);
```

#### user_preferences
```sql
CREATE TABLE user_preferences (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,

    -- Location Preferences
    preferred_countries TEXT[],
    preferred_states TEXT[],
    preferred_cities TEXT[],
    max_distance_km INTEGER,

    -- Budget Preferences
    min_price DECIMAL(15, 2),
    max_price DECIMAL(15, 2),
    currency VARCHAR(3) DEFAULT 'USD',

    -- Property Preferences
    property_types TEXT[],
    min_bedrooms INTEGER,
    min_bathrooms DECIMAL(3, 1),
    min_square_feet INTEGER,

    -- Investment Criteria
    min_roi DECIMAL(5, 2),
    max_risk_score DECIMAL(5, 2),

    -- Notifications
    email_notifications BOOLEAN DEFAULT TRUE,
    sms_notifications BOOLEAN DEFAULT FALSE,
    notification_frequency VARCHAR(20) DEFAULT 'daily',

    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW(),

    UNIQUE(user_id)
);
```

#### user_favorites
```sql
CREATE TABLE user_favorites (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    property_id UUID REFERENCES properties(id) ON DELETE CASCADE,
    notes TEXT,
    created_at TIMESTAMP DEFAULT NOW(),

    UNIQUE(user_id, property_id)
);

CREATE INDEX idx_favorites_user ON user_favorites(user_id);
```

#### subscriptions
```sql
CREATE TABLE subscriptions (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    stripe_subscription_id VARCHAR(100),
    tier VARCHAR(20) NOT NULL,
    status VARCHAR(20) NOT NULL,
    current_period_start TIMESTAMP,
    current_period_end TIMESTAMP,
    cancel_at_period_end BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_subscriptions_user ON subscriptions(user_id);
```

#### scraping_jobs
```sql
CREATE TABLE scraping_jobs (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source VARCHAR(100) NOT NULL,
    country VARCHAR(2) NOT NULL,
    status VARCHAR(20) NOT NULL,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    properties_found INTEGER DEFAULT 0,
    properties_added INTEGER DEFAULT 0,
    properties_updated INTEGER DEFAULT 0,
    error_message TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

CREATE INDEX idx_scraping_jobs_status ON scraping_jobs(status);
CREATE INDEX idx_scraping_jobs_created ON scraping_jobs(created_at DESC);
```

## 3. API Endpoints

### 3.1 Authentication
```
POST   /api/v1/auth/register
POST   /api/v1/auth/login
POST   /api/v1/auth/refresh
POST   /api/v1/auth/logout
POST   /api/v1/auth/forgot-password
POST   /api/v1/auth/reset-password
GET    /api/v1/auth/verify-email/{token}
```

### 3.2 Users
```
GET    /api/v1/users/me
PUT    /api/v1/users/me
DELETE /api/v1/users/me
GET    /api/v1/users/me/preferences
PUT    /api/v1/users/me/preferences
```

### 3.3 Properties
```
GET    /api/v1/properties              # List with filters
GET    /api/v1/properties/{id}         # Get single property
GET    /api/v1/properties/top-10       # Get personalized top 10
GET    /api/v1/properties/search       # Advanced search
POST   /api/v1/properties/{id}/favorite
DELETE /api/v1/properties/{id}/favorite
GET    /api/v1/properties/favorites    # User's favorites
```

### 3.4 Subscriptions
```
GET    /api/v1/subscriptions
POST   /api/v1/subscriptions/create-checkout-session
POST   /api/v1/subscriptions/cancel
POST   /api/v1/subscriptions/webhook  # Stripe webhook
```

### 3.5 Analytics
```
GET    /api/v1/analytics/dashboard
GET    /api/v1/analytics/market-trends
GET    /api/v1/analytics/property/{id}/insights
```

## 4. Data Collection Strategy

### 4.1 Scraping Architecture
```python
# Scraper Base Class Structure
class BaseScraper:
    def __init__(self, country, config):
        self.country = country
        self.config = config
        self.session = requests.Session()

    def scrape(self):
        """Main scraping method"""
        pass

    def extract_properties(self, html):
        """Extract property data from HTML"""
        pass

    def normalize_data(self, raw_data):
        """Convert to standard format"""
        pass

    def save_to_database(self, properties):
        """Save extracted properties"""
        pass
```

### 4.2 Data Sources

#### United States
- **Auction.com**: Web scraping (check ToS)
- **Zillow API**: Official API (requires key)
- **Realtor.com API**: Available for partners
- **County websites**: Public records scraping

#### United Kingdom
- **Rightmove**: Web scraping (careful with ToS)
- **Zoopla**: Consider API partnership
- **OnTheMarket**: Web scraping

#### Australia
- **Domain.com.au**: API available
- **Realestate.com.au**: Consider partnership

### 4.3 Scraping Schedule
- **High Priority Sources**: Every 6 hours
- **Medium Priority**: Daily at 2 AM
- **Low Priority**: Weekly

### 4.4 Rate Limiting & Ethics
```python
SCRAPING_CONFIG = {
    'request_delay': 2,  # seconds between requests
    'concurrent_requests': 3,
    'retry_attempts': 3,
    'timeout': 30,
    'user_agent': 'LovableAI Property Aggregator (contact@lovableai.com)',
    'respect_robots_txt': True
}
```

## 5. Ranking Algorithm

### 5.1 ROI Calculation
```python
def calculate_roi(property_data):
    """
    ROI = (Estimated Profit / Total Investment) * 100

    Where:
    - Estimated Profit = (Market Value - Total Investment)
    - Total Investment = (Auction Price + Repair Costs + Closing Costs)
    """
    auction_price = property_data['auction_price']
    market_value = property_data['estimated_value']
    repair_cost = estimate_repair_cost(property_data)
    closing_cost = auction_price * 0.05  # ~5% closing costs

    total_investment = auction_price + repair_cost + closing_cost
    estimated_profit = market_value - total_investment

    roi = (estimated_profit / total_investment) * 100

    return {
        'roi': roi,
        'estimated_profit': estimated_profit,
        'total_investment': total_investment
    }
```

### 5.2 Scoring System
```python
def calculate_overall_score(property_data, user_preferences):
    """
    Weighted scoring system (0-100)
    """
    weights = {
        'roi': 0.35,
        'location': 0.25,
        'property_condition': 0.20,
        'market_trend': 0.15,
        'risk_level': 0.05
    }

    scores = {
        'roi': score_roi(property_data['roi']),
        'location': score_location(property_data, user_preferences),
        'property_condition': score_condition(property_data),
        'market_trend': score_market_trend(property_data),
        'risk_level': score_risk(property_data)
    }

    overall = sum(scores[k] * weights[k] for k in weights)
    return overall
```

## 6. Security Measures

### 6.1 Authentication
- JWT tokens with 24-hour expiration
- Refresh tokens with 30-day expiration
- Password hashing with bcrypt (cost factor 12)
- Email verification required
- Rate limiting on auth endpoints (5 attempts per 15 min)

### 6.2 API Security
- CORS configured for frontend domains only
- HTTPS only in production
- Rate limiting per user (100 req/min for free, 1000 for pro)
- Input validation with Pydantic
- SQL injection prevention via ORM

### 6.3 Data Privacy
- GDPR compliance (EU users)
- CCPA compliance (California users)
- User data export functionality
- Right to be forgotten (account deletion)
- Encrypted sensitive data (AES-256)

## 7. Subscription Tiers

### Free Tier
- View top 10 properties (refreshed weekly)
- Basic property details
- 1 saved search
- Email notifications (weekly digest)

### Basic Tier ($9/month)
- View top 50 properties (refreshed daily)
- Full property details
- 5 saved searches
- Email notifications (daily)
- Basic analytics
- Export to CSV

### Pro Tier ($49/month)
- Unlimited property access (refreshed every 6 hours)
- Advanced analytics and insights
- Unlimited saved searches
- Email + SMS notifications (real-time)
- Advanced filtering
- ML-powered predictions
- Priority support
- API access (100 calls/day)
- Export to PDF/CSV

## 8. Performance Targets

- **API Response Time**: <200ms (p95)
- **Page Load Time**: <2s (initial load)
- **Database Queries**: <50ms average
- **Property Updates**: Every 6 hours minimum
- **Uptime**: 99.9%
- **Concurrent Users**: Support 1000+ simultaneously

## 9. Monitoring & Logging

### Metrics to Track
- API endpoint response times
- Error rates by endpoint
- User signup/conversion rates
- Subscription churn rate
- Scraping success rates
- Database query performance
- Cache hit rates

### Tools
- **Application Monitoring**: Sentry (error tracking)
- **Metrics**: Prometheus + Grafana
- **Logging**: Structured JSON logs
- **Uptime Monitoring**: UptimeRobot or Pingdom

## 10. Development Workflow

### Local Development
```bash
# Start all services
docker-compose up -d

# Run backend
cd backend
python -m uvicorn app.main:app --reload

# Run frontend
cd frontend
npm start

# Run Celery worker
celery -A app.celery worker --loglevel=info
```

### Testing
- Unit tests: pytest (backend), Jest (frontend)
- Integration tests: pytest with TestClient
- E2E tests: Cypress
- Coverage target: 80%+

### Deployment
1. Push to `main` branch
2. GitHub Actions runs tests
3. Build Docker images
4. Deploy to staging
5. Run smoke tests
6. Deploy to production (manual approval)

## 11. Cost Optimization

- Use database connection pooling
- Implement aggressive caching (Redis)
- CDN for static assets
- Lazy load images
- Pagination for large lists
- Database query optimization
- Auto-scaling based on load
- Use spot instances for scraping workers

## 12. Future Enhancements (Post-MVP)

- Mobile apps (React Native)
- AI chatbot for property questions
- Virtual property tours (3D)
- Mortgage calculator integration
- Title and legal document analysis
- Community forum
- Property portfolio tracking
- Automated bidding (with legal checks)
- Partnership integrations
- White-label solution for agencies
