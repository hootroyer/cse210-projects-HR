# Getting Started with LovableAI Development

This guide will walk you through setting up your development environment and building your first feature.

## Table of Contents
1. [Prerequisites](#prerequisites)
2. [Development Setup](#development-setup)
3. [Running the Application](#running-the-application)
4. [Adding Your First Feature](#adding-your-first-feature)
5. [Testing](#testing)
6. [Common Issues](#common-issues)

## Prerequisites

### Required Software

1. **Docker & Docker Compose** (Recommended)
   - [Install Docker](https://docs.docker.com/get-docker/)
   - [Install Docker Compose](https://docs.docker.com/compose/install/)

2. **Alternative: Local Development**
   - Python 3.11+
   - Node.js 18+
   - PostgreSQL 15+
   - Redis 7+

3. **Development Tools**
   - Git
   - Code editor (VS Code recommended)
   - Postman or similar API testing tool

### Optional but Recommended
- VS Code extensions:
  - Python
  - ESLint
  - Prettier
  - Docker

## Development Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/lovableai.git
cd lovableai
```

### Step 2: Environment Configuration

#### Backend Configuration
```bash
cd backend
cp .env.example .env
```

Edit `backend/.env` and configure:

```bash
# Required - Generate secure keys
SECRET_KEY=your-secret-key-here
JWT_SECRET_KEY=your-jwt-secret-here

# Database (Docker uses these defaults)
DATABASE_URL=postgresql://lovableai:password@localhost:5432/lovableai_db

# Redis
REDIS_URL=redis://localhost:6379/0

# Optional - External APIs (can leave blank for MVP)
ZILLOW_API_KEY=
GOOGLE_MAPS_API_KEY=
STRIPE_API_KEY=
SENDGRID_API_KEY=
```

To generate secure keys:
```bash
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

#### Frontend Configuration
Create `frontend/.env`:
```bash
REACT_APP_API_URL=http://localhost:8000/api/v1
```

### Step 3: Choose Your Setup Method

#### Option A: Docker (Easiest)

```bash
# From project root
docker-compose up -d

# Wait for services to start (30-60 seconds)
docker-compose logs -f

# Initialize database
docker-compose exec backend python -c "from app.config.database import init_db; init_db()"
```

#### Option B: Local Development

**Backend:**
```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Ensure PostgreSQL is running
# Create database: createdb lovableai_db

# Initialize database
python -c "from app.config.database import init_db; init_db()"

# Run backend
uvicorn app.main:app --reload
```

**Frontend:**
```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

**Background Workers:**
```bash
cd backend
source venv/bin/activate

# Terminal 1: Celery worker
celery -A app.celery worker --loglevel=info

# Terminal 2: Celery beat
celery -A app.celery beat --loglevel=info
```

## Running the Application

### Verify Services

1. **Backend API**: http://localhost:8000
   - Health check: http://localhost:8000/api/health
   - API docs: http://localhost:8000/api/docs

2. **Frontend**: http://localhost:3000

3. **Database**: localhost:5432
   ```bash
   # Docker
   docker-compose exec postgres psql -U lovableai lovableai_db

   # Local
   psql -U lovableai lovableai_db
   ```

4. **Redis**: localhost:6379
   ```bash
   # Docker
   docker-compose exec redis redis-cli ping

   # Local
   redis-cli ping
   ```

### Test the API

Using curl:
```bash
# Register a user
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"test123","first_name":"Test"}'

# Login
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test@example.com&password=test123"
```

Using Postman:
1. Import the collection from `docs/postman_collection.json` (TODO)
2. Set environment variable `BASE_URL` to `http://localhost:8000`

## Adding Your First Feature

Let's add a "Property Favorites" feature as an example.

### Step 1: Database Model

Create `backend/app/models/favorite.py`:

```python
from sqlalchemy import Column, ForeignKey, DateTime
from sqlalchemy.dialects.postgresql import UUID
from datetime import datetime
import uuid

from app.models.base import Base

class Favorite(Base):
    __tablename__ = "favorites"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    property_id = Column(UUID(as_uuid=True), ForeignKey("properties.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
```

### Step 2: API Endpoint

Add to `backend/app/api/properties.py`:

```python
@router.post("/{property_id}/favorite")
async def add_favorite(
    property_id: str,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Implementation
    pass
```

### Step 3: Frontend Component

Create `frontend/src/components/FavoriteButton.js`:

```javascript
import React from 'react';
import { IconButton } from '@mui/material';
import FavoriteIcon from '@mui/icons-material/Favorite';

function FavoriteButton({ propertyId }) {
  const handleClick = async () => {
    // API call
  };

  return (
    <IconButton onClick={handleClick}>
      <FavoriteIcon />
    </IconButton>
  );
}

export default FavoriteButton;
```

### Step 4: Test Your Feature

Backend test (`backend/tests/test_favorites.py`):
```python
def test_add_favorite(client, auth_headers):
    response = client.post(
        "/api/v1/properties/123/favorite",
        headers=auth_headers
    )
    assert response.status_code == 200
```

Frontend test (`frontend/src/components/FavoriteButton.test.js`):
```javascript
import { render, screen } from '@testing-library/react';
import FavoriteButton from './FavoriteButton';

test('renders favorite button', () => {
  render(<FavoriteButton propertyId="123" />);
  // assertions
});
```

## Testing

### Backend Tests

```bash
cd backend

# Run all tests
pytest

# Run specific test file
pytest tests/test_auth.py

# Run with coverage
pytest --cov=app tests/

# Run with verbose output
pytest -v
```

### Frontend Tests

```bash
cd frontend

# Run all tests
npm test

# Run with coverage
npm test -- --coverage

# Run specific test
npm test FavoriteButton.test.js
```

### Integration Tests

```bash
# Ensure all services are running
docker-compose up -d

# Run integration tests
cd backend
pytest tests/integration/ -v
```

## Common Issues

### Issue 1: Database Connection Failed

**Solution:**
```bash
# Check if PostgreSQL is running
docker-compose ps postgres

# View logs
docker-compose logs postgres

# Restart database
docker-compose restart postgres
```

### Issue 2: Port Already in Use

**Solution:**
```bash
# Find process using port
lsof -i :8000  # Backend
lsof -i :3000  # Frontend

# Kill process
kill -9 <PID>

# Or change port in docker-compose.yml
```

### Issue 3: Module Import Errors

**Solution:**
```bash
# Backend
cd backend
source venv/bin/activate
pip install -r requirements.txt

# Frontend
cd frontend
rm -rf node_modules package-lock.json
npm install
```

### Issue 4: Database Migrations

**Solution:**
```bash
cd backend

# Create migration
alembic revision --autogenerate -m "description"

# Apply migrations
alembic upgrade head

# Rollback
alembic downgrade -1
```

### Issue 5: Celery Worker Not Processing Tasks

**Solution:**
```bash
# Check worker status
docker-compose logs celery_worker

# Restart worker
docker-compose restart celery_worker

# Check Redis connection
docker-compose exec redis redis-cli ping
```

## Development Workflow

### Daily Workflow

1. **Start services**
   ```bash
   docker-compose up -d
   ```

2. **Check logs**
   ```bash
   docker-compose logs -f backend frontend
   ```

3. **Make changes**
   - Backend changes auto-reload with `--reload` flag
   - Frontend hot-reloads automatically

4. **Test changes**
   ```bash
   # Backend
   pytest tests/

   # Frontend
   npm test
   ```

5. **Commit**
   ```bash
   git add .
   git commit -m "feat: description"
   git push
   ```

### Before Committing

1. Run tests
2. Check code style
   ```bash
   # Backend
   black app/
   flake8 app/

   # Frontend
   npm run lint
   ```
3. Update documentation if needed

## Next Steps

1. **Read the Documentation**
   - [Technical Specification](TECHNICAL_SPEC.md)
   - [Project Roadmap](../LOVABLEAI_ROADMAP.md)

2. **Explore the Codebase**
   - Review existing API endpoints
   - Understand the scraper architecture
   - Study the frontend components

3. **Implement a Feature**
   - Pick a task from the roadmap
   - Create a feature branch
   - Implement, test, and submit PR

4. **Join the Community**
   - Discord: [link]
   - Weekly dev calls: [schedule]

## Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Material-UI](https://mui.com/)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)
- [Celery Documentation](https://docs.celeryq.dev/)

Happy coding! 🚀
