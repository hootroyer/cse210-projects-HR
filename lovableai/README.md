# 🏆 LovableAI - Global Auction Property SaaS Platform

> Democratizing global real estate investing through AI-powered auction property discovery and analysis

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![React 18](https://img.shields.io/badge/react-18-blue.svg)](https://reactjs.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.109-green.svg)](https://fastapi.tiangolo.com/)

## 📋 Overview

LovableAI is a comprehensive SaaS platform that automates the discovery and analysis of real estate auction properties worldwide. Our intelligent system scours thousands of auction listings daily, applies advanced ROI calculations, and delivers personalized "Top 10" property recommendations to investors globally.

### Key Features

- **Automated Property Discovery**: Collect data from 50+ countries via APIs and ethical web scraping
- **Smart ROI Analysis**: ML-powered ranking algorithm considering price, location, market trends, and risk
- **Personalized Dashboard**: Customizable filters, saved searches, and real-time alerts
- **Global Coverage**: Multi-language, multi-currency support with regional compliance (GDPR, CCPA)
- **Tiered Subscriptions**: Free, Basic ($9/mo), and Pro ($49/mo) plans

## 🚀 Quick Start

### Prerequisites

- Docker & Docker Compose (recommended)
- OR: Python 3.11+, Node.js 18+, PostgreSQL 15+, Redis 7+

### Option 1: Docker (Recommended)

```bash
# Clone the repository
git clone https://github.com/yourusername/lovableai.git
cd lovableai

# Copy environment file
cp backend/.env.example backend/.env

# Edit backend/.env with your configuration
nano backend/.env

# Start all services
docker-compose up -d

# Initialize database
docker-compose exec backend python -c "from app.config.database import init_db; init_db()"

# Access the application
# Frontend: http://localhost:3000
# Backend API: http://localhost:8000
# API Docs: http://localhost:8000/api/docs
```

### Option 2: Manual Setup

#### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy and configure environment
cp .env.example .env
# Edit .env with your database credentials

# Initialize database
python -c "from app.config.database import init_db; init_db()"

# Run development server
uvicorn app.main:app --reload
```

#### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

#### Start Background Workers

```bash
cd backend

# Terminal 1: Celery worker
celery -A app.celery worker --loglevel=info

# Terminal 2: Celery beat (scheduler)
celery -A app.celery beat --loglevel=info
```

## 📁 Project Structure

```
lovableai/
├── backend/                # FastAPI backend
│   ├── app/
│   │   ├── api/           # API endpoints
│   │   │   ├── auth.py
│   │   │   ├── properties.py
│   │   │   ├── users.py
│   │   │   ├── subscriptions.py
│   │   │   └── analytics.py
│   │   ├── models/        # SQLAlchemy models
│   │   │   ├── user.py
│   │   │   └── property.py
│   │   ├── scrapers/      # Web scrapers
│   │   │   ├── base_scraper.py
│   │   │   └── sample_scraper.py
│   │   ├── services/      # Business logic
│   │   ├── utils/         # Utilities
│   │   │   ├── security.py
│   │   │   └── auth.py
│   │   ├── config/        # Configuration
│   │   │   ├── settings.py
│   │   │   └── database.py
│   │   └── main.py        # FastAPI app entry
│   ├── migrations/        # Alembic migrations
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/              # React frontend
│   ├── src/
│   │   ├── components/   # Reusable components
│   │   ├── pages/        # Page components
│   │   ├── store/        # Redux store
│   │   ├── services/     # API services
│   │   ├── App.js
│   │   └── index.js
│   ├── public/
│   ├── package.json
│   └── Dockerfile.dev
├── docs/                  # Documentation
│   └── TECHNICAL_SPEC.md
├── scripts/               # Utility scripts
├── tests/                 # Test files
├── docker-compose.yml
├── LOVABLEAI_ROADMAP.md
└── README.md
```

## 🛠 Technology Stack

### Backend
- **Framework**: FastAPI (Python 3.11+)
- **Database**: PostgreSQL 15
- **Cache/Queue**: Redis 7
- **Task Queue**: Celery
- **ORM**: SQLAlchemy
- **Authentication**: JWT

### Frontend
- **Framework**: React 18 with TypeScript
- **State Management**: Redux Toolkit
- **UI Library**: Material-UI (MUI)
- **Routing**: React Router v6
- **HTTP Client**: Axios

### DevOps
- **Containerization**: Docker & Docker Compose
- **CI/CD**: GitHub Actions
- **Cloud**: AWS/GCP (production)

## 📚 API Documentation

Once the backend is running, visit:
- **Swagger UI**: http://localhost:8000/api/docs
- **ReDoc**: http://localhost:8000/api/redoc

### Key Endpoints

#### Authentication
```
POST /api/v1/auth/register  - Register new user
POST /api/v1/auth/login     - Login and get token
GET  /api/v1/auth/me        - Get current user
```

#### Properties
```
GET  /api/v1/properties          - List properties (with filters)
GET  /api/v1/properties/top-10   - Get personalized top 10
GET  /api/v1/properties/{id}     - Get property details
GET  /api/v1/properties/search   - Advanced search
```

#### Subscriptions
```
GET  /api/v1/subscriptions       - Get user subscription
POST /api/v1/subscriptions/create-checkout-session
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest tests/ -v
pytest --cov=app tests/  # With coverage
```

### Frontend Tests
```bash
cd frontend
npm test
npm test -- --coverage
```

## 🌍 Supported Markets

### Phase 1 (MVP)
- 🇺🇸 United States
- 🇬🇧 United Kingdom
- 🇦🇺 Australia

### Phase 2 (Expansion)
- 🇨🇦 Canada
- 🇩🇪 Germany
- 🇫🇷 France
- 🇪🇸 Spain
- 🇮🇹 Italy
- And 50+ more countries...

## 💰 Pricing Tiers

| Feature | Free | Basic ($9/mo) | Pro ($49/mo) |
|---------|------|---------------|--------------|
| Properties | Top 10 weekly | Top 50 daily | Unlimited |
| Saved Searches | 1 | 5 | Unlimited |
| Email Alerts | Weekly | Daily | Real-time |
| SMS Alerts | ❌ | ❌ | ✅ |
| Advanced Analytics | ❌ | Basic | Advanced |
| ML Predictions | ❌ | ❌ | ✅ |
| Export Data | ❌ | CSV | PDF + CSV |
| API Access | ❌ | ❌ | 100 calls/day |
| Support | Email | Email | Priority |

## 🔒 Security & Compliance

- **Authentication**: JWT tokens with bcrypt password hashing
- **Data Encryption**: AES-256 for sensitive data
- **HTTPS Only**: In production
- **Rate Limiting**: Tier-based API limits
- **GDPR Compliant**: EU data protection
- **CCPA Compliant**: California privacy rights
- **Ethical Scraping**: Respects robots.txt and ToS

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guidelines](CONTRIBUTING.md).

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📖 Documentation

- [Technical Specification](docs/TECHNICAL_SPEC.md)
- [Project Roadmap](LOVABLEAI_ROADMAP.md)
- [API Documentation](http://localhost:8000/api/docs) (when running)

## 🗺 Roadmap

### Phase 1: MVP (Months 1-3) ✅ In Progress
- [x] Backend API foundation
- [x] Database schema
- [x] Sample scraper
- [x] Frontend foundation
- [ ] Authentication flow
- [ ] Property listing & details
- [ ] Subscription integration

### Phase 2: Beta (Months 4-5)
- [ ] ML-powered ranking
- [ ] Email notifications
- [ ] Advanced analytics
- [ ] Beta user testing
- [ ] Performance optimization

### Phase 3: Launch (Months 6-12)
- [ ] Production deployment
- [ ] Marketing campaign
- [ ] Mobile apps
- [ ] Global expansion (50+ countries)
- [ ] Advanced features

## ⚠️ Important Legal Notes

### Web Scraping
- **Always review** terms of service before scraping any website
- **Respect** robots.txt files
- **Implement** rate limiting and polite scraping practices
- **Consider** API partnerships over scraping when possible
- **Consult** legal counsel for each new data source

### Data Sources
This platform is designed to work with:
1. Official APIs (preferred)
2. Publicly available data
3. Ethical web scraping (with ToS compliance)
4. Licensed data feeds

## 📞 Support

- **Documentation**: [docs/](docs/)
- **Email**: support@lovableai.com
- **GitHub Issues**: [Issues](https://github.com/yourusername/lovableai/issues)

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- FastAPI for the amazing web framework
- React and Material-UI teams
- All open-source contributors

---

**Built with ❤️ for real estate investors worldwide**

Ready to find your next great property investment? [Get Started](http://localhost:3000) 🚀
