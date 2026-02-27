# 🍪 CookieGPT

**Self-Hostable AI Baking Companion and Research Assistant**

CookieGPT is a privacy-first, self-hostable AI-powered baking companion that helps you store research, generate and save recipes, track versions, and get intelligent suggestions—all while maintaining complete data ownership.

![CookieGPT](https://img.shields.io/badge/AI-Baking%20Assistant-1CCACB?style=for-the-badge)
![License](https://img.shields.io/badge/license-MIT-blue?style=for-the-badge)
![Next.js](https://img.shields.io/badge/Next.js-16-black?style=for-the-badge&logo=next.js)
![FastAPI](https://img.shields.io/badge/FastAPI-Python-009688?style=for-the-badge&logo=fastapi)

## ✨ Features

- 💬 **Chat & Thread Management** - Pin, archive, and tag conversations with drag-and-drop organization
- 📚 **Recipe Memory & Library** - Version control for recipes, mark keepers, import/export to Markdown/PDF
- 🤖 **Model Agnostic** - Support for OpenAI, Anthropic (Claude), and Ollama (local models)
- 🔒 **Privacy-First** - Self-hosted with PostgreSQL or SQLite, encrypted backups, complete data ownership
- 🎯 **Smart Stuck Assistant** - Context-aware suggestions, troubleshooting, and ingredient substitutions
- 🎨 **Beautiful UI** - Cozy, turquoise-themed interface with playful cookie monster mascot

## 🚀 Quick Start

### Prerequisites

- **Docker & Docker Compose** (recommended) OR
- **Python 3.11+** and **Bun** for manual installation
- **PostgreSQL 15+** (if not using Docker)
- **OpenAI API Key** (or Anthropic/Ollama setup)

### Option 1: Docker Compose (Recommended)

1. **Clone the repository**
   ```bash
   git clone https://github.com/JamesHensman1/cookie-gpt.git
   cd cookie-gpt
   ```

2. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

3. **Start the services**
   ```bash
   docker-compose up -d
   ```

4. **Initialize the database**
   ```bash
   docker-compose exec backend python -c "from app.core.database import Base, engine; Base.metadata.create_all(bind=engine)"
   ```

5. **Access the application**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Docs: http://localhost:8000/docs

### Option 2: Manual Installation

#### Backend Setup

1. **Navigate to backend directory**
   ```bash
   cd backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Initialize database**
   ```bash
   python -c "from app.core.database import Base, engine; Base.metadata.create_all(bind=engine)"
   ```

6. **Run the backend**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

#### Frontend Setup

1. **Navigate to frontend directory**
   ```bash
   cd frontend
   ```

2. **Install Bun** (if not already installed)
   ```bash
   curl -fsSL https://bun.sh/install | bash
   ```

3. **Install dependencies**
   ```bash
   bun install
   ```

4. **Set up environment**
   ```bash
   cp .env.local.example .env.local
   # Edit .env.local if needed
   ```

5. **Run the frontend**
   ```bash
   bun run dev
   ```

## 📁 Project Structure

```
cookie-gpt/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   │   └── routes/     # Endpoint definitions
│   │   ├── core/           # Core configuration
│   │   ├── models/         # SQLAlchemy models
│   │   ├── schemas/        # Pydantic schemas
│   │   └── services/       # Business logic (AI integrations)
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/               # Next.js 16 frontend
│   ├── app/               # App router pages
│   ├── lib/               # Utilities (API client, store)
│   ├── Dockerfile
│   └── package.json
├── docker-compose.yml     # Docker orchestration
├── .env.example          # Environment template
└── README.md
```

## 🔧 Configuration

### Environment Variables

#### Backend (.env or backend/.env)
```env
DATABASE_URL=postgresql://cookiegpt:cookiegpt@localhost:5432/cookiegpt
SECRET_KEY=your-secret-key-here
OPENAI_API_KEY=sk-your-openai-key
OPENAI_MODEL=gpt-4-turbo-preview
```

#### Frontend (.env.local)
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

### AI Provider Configuration

**OpenAI (Default)**
- Set `OPENAI_API_KEY` in your environment
- Choose model via `OPENAI_MODEL` (default: gpt-4-turbo-preview)

**Anthropic Claude** (Coming Soon)
- Set `ANTHROPIC_API_KEY`
- Model selection in service layer

**Ollama (Local)** (Coming Soon)
- Set `OLLAMA_ENDPOINT=http://localhost:11434`
- Install and run Ollama locally

## 📚 API Documentation

Once the backend is running, visit:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Key Endpoints

- `POST /api/auth/register` - Create new user
- `POST /api/auth/login` - Login and get token
- `POST /api/threads` - Create conversation thread
- `POST /api/chat` - Send message and get AI response
- `GET /api/recipes` - List recipes
- `POST /api/recipes` - Create new recipe

## 🎨 Tech Stack

### Frontend
- **Next.js 16** - React framework with App Router
- **Bun** - Fast JavaScript runtime and package manager
- **Tailwind CSS 4** - Utility-first CSS
- **Zustand** - State management
- **React Query** - Data fetching and caching
- **Axios** - HTTP client

### Backend
- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - SQL toolkit and ORM
- **PostgreSQL** - Production database
- **OpenAI SDK** - AI integration
- **Python-JOSE** - JWT tokens
- **Passlib** - Password hashing

## 🧪 Development

### Running Tests
```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
bun test
```

### Database Migrations
```bash
# Create migration
cd backend
alembic revision --autogenerate -m "Description"

# Apply migrations
alembic upgrade head
```

### Linting & Formatting
```bash
# Backend
cd backend
black .
flake8 .

# Frontend
cd frontend
bun run lint
```

## 🐳 Docker Commands

```bash
# Start services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild after changes
docker-compose up -d --build

# Access database
docker-compose exec db psql -U cookiegpt -d cookiegpt
```

## 🔐 Security

- **Authentication**: JWT tokens with bcrypt password hashing
- **CORS**: Configurable allowed origins
- **API Keys**: Encrypted storage in database
- **Environment**: Sensitive data in .env files (never committed)

## 🗺️ Roadmap

### Phase 1: MVP (In Progress)
- [x] Basic chat interface
- [x] Thread management
- [x] OpenAI integration
- [x] Recipe storage
- [x] Docker deployment
- [ ] User authentication UI
- [ ] Recipe versioning UI

### Phase 2: Essential Features
- [ ] Multi-provider support (Anthropic, Ollama)
- [ ] Recipe import/export (Markdown/PDF)
- [ ] Thread tagging and search
- [ ] Admin panel
- [ ] Rate limiting

### Phase 3: Advanced Features
- [ ] Smart stuck assistant
- [ ] Advanced filtering
- [ ] Webhook support
- [ ] Plugin system
- [ ] Mobile optimization

## 📄 License

MIT License - See LICENSE file for details

## 🤝 Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 🐛 Issues & Support

- **Issues**: https://github.com/JamesHensman1/cookie-gpt/issues
- **Discussions**: https://github.com/JamesHensman1/cookie-gpt/discussions

## 🙏 Acknowledgments

- Inspired by the need for privacy-first AI tools
- Built with modern web technologies
- Designed with bakers and tinkerers in mind

---

**Made with 🍪 and ❤️ by the CookieGPT Team**
