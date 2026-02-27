# CookieGPT - Project Specification

## Overview
CookieGPT is a self-hostable AI-powered baking companion and research assistant. It combines conversational AI with recipe management, allowing users to save research, generate recipes, track versions, and get intelligent suggestions - all while maintaining privacy and data ownership.

## Core Features

### 1. Chat & Thread Management
- **Multi-threaded conversations**: Create, pin, archive, and tag chat threads
- **Drag-and-drop reordering**: Organize threads by priority
- **Inline renaming**: Quick thread name editing
- **Thread contexts**: Each thread maintains its own conversation history
- **Search & filter**: Find threads by tags, keywords, or metadata
- **Quick access**: Pinned threads for frequently used conversations

### 2. Recipe Memory & Research Library
- **Recipe versioning**: Track multiple iterations of recipes (e.g., v4.2)
- **Mark keepers**: Flag successful recipes for easy reference
- **Compare outcomes**: Side-by-side version comparisons
- **Import/Export**:
  - Import via URL or paste
  - Export to Markdown or PDF
- **Research notes**: Store general baking research alongside recipes
- **Version history**: Track what changed between recipe iterations

### 3. AI Model Integration (Model Agnostic)
- **Multiple backend support**:
  - Anthropic (Claude)
  - OpenAI (GPT)
  - Ollama (local/self-hosted models)
- **Hot-swappable models**: Switch models without rewriting chats
- **Model routing**: Route different users or threads to different models
- **Fallback configuration**: Primary/backup model setup

### 4. Smart "Stuck Assistant"
- **Context-aware suggestions**: Adapts to conversation context
- **Recipe troubleshooting**: Timing fixes, temperature adjustments
- **Ingredient substitutions**: Smart alternative suggestions
- **Proactive help**: Detects issues and offers solutions
- **Thread linking**: Pull relevant info from research threads

### 5. Privacy-First Storage
- **Database options**:
  - SQLite (single-file, portable)
  - PostgreSQL (multi-user, scalable)
- **Encrypted backups**: Optional encryption for sensitive data
- **On-device caching**: Optional local storage for offline access
- **Data portability**: Easy export of all user data
- **Self-hosted**: Complete data ownership

### 6. Pre-Seeded Content & Starters
- **Demo recipes**: Optional pre-loaded recipes for new users
- **Research prompts**: Starter conversation templates
- **Demo threads**: Example conversations showing capabilities
- **Toggle on/off**: Easy disable for production use

## Technical Architecture

### Frontend
- **Framework**: Modern web framework (React, Vue, or Svelte recommended)
- **UI Design**:
  - Color scheme: Turquoise (#1CCACB), Cookie (#E8D3B0), Navy (#1D2935), Cream (#FDF6ED)
  - Rounded corners and soft shadows
  - Cookie/baking theme with playful monster mascot
  - Responsive design (mobile-first)
  - Accessibility: ARIA labels, keyboard navigation
- **Components**:
  - Chat interface with message bubbles
  - Thread sidebar with drag-and-drop
  - Recipe cards with versioning UI
  - Filter/search components
  - Settings/configuration UI
  - Suggestion bubbles

### Backend
- **Language**: Node.js, Python, or Go
- **API Structure**: RESTful or GraphQL
- **Core endpoints**:
  - `/api/chat` - Send/receive messages
  - `/api/threads` - CRUD for threads
  - `/api/recipes` - Recipe management
  - `/api/import-recipe` - Import from URL/paste
  - `/api/save-thread` - Persist thread state
  - `/api/poll-suggestions` - Get AI suggestions
  - `/api/export` - Export data (PDF/Markdown)
- **Authentication**: Token-based or session cookies
- **Rate limiting**: Per-user quotas and throttling

### Database Schema (Conceptual)

```sql
-- Users
users (id, username, email, password_hash, role, created_at)

-- Threads/Conversations
threads (id, user_id, title, pinned, archived, tags, created_at, updated_at)

-- Messages
messages (id, thread_id, role, content, model_used, timestamp)

-- Recipes
recipes (id, user_id, title, version, content, difficulty, dietary_tags, is_keeper, created_at)

-- Recipe Versions
recipe_versions (id, recipe_id, version_number, changes, notes, timestamp)

-- User Settings
user_settings (user_id, api_provider, api_key_encrypted, model_preference, quota_limit)
```

### AI Integration Layer
- **Provider abstraction**: Unified interface for all AI providers
- **Conversation management**: Maintain context across messages
- **Prompt engineering**: System prompts for baking domain
- **Token management**: Track usage and costs
- **Error handling**: Fallback and retry logic

### Storage & Data Management
- **Local storage**: SQLite for single-user deployments
- **Production storage**: PostgreSQL for multi-user
- **File storage**: Recipe images, exports (local filesystem or S3)
- **Backup system**: Automated encrypted backups
- **Migration tools**: Easy data export/import

## Installation & Deployment

### Docker Compose (Recommended)
```yaml
services:
  cookiegpt-app:
    build: .
    ports:
      - "3500:3500"
    environment:
      - DATABASE_URL=${DATABASE_URL}
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - OLLAMA_ENDPOINT=${OLLAMA_ENDPOINT}
    volumes:
      - ./data:/app/data

  cookiegpt-db:
    image: postgres:15
    environment:
      - POSTGRES_DB=cookiegpt
      - POSTGRES_PASSWORD=${DB_PASSWORD}
    volumes:
      - postgres-data:/var/lib/postgresql/data
```

### Bare Metal
- Binary builds for Linux/macOS/Windows
- Systemd service file for Linux
- Configuration via .env or config file
- Manual database setup

### Configuration UI
- Web-based setup wizard
- API key management (encrypted storage)
- Model selection and routing
- User quota configuration
- Backup/restore interface

## Admin Features

### User Management
- **Role-based access**: Admin, User roles
- **Quotas**: Per-user rate limits
- **API routing**: User-specific model preferences
- **Usage tracking**: Monitor API consumption

### Data Control
- **Retention policies**: Auto-delete old data
- **Export tools**: Bulk data export
- **Backup scheduling**: Automated encrypted backups
- **Audit logs**: Track user actions

### System Health
- **Monitoring**: API health checks
- **Metrics**: Usage statistics, error rates
- **Alerts**: Quota warnings, API failures

## API & Extensibility

### Public API
- RESTful endpoints for all core functions
- Webhook support for:
  - Recipe completion events
  - Auto-tagging triggers
  - External integrations
- Authentication via API tokens
- Rate limiting and throttling

### Plugin System
- Custom prompt profiles
- Recipe import plugins (from various sources)
- Export format plugins
- Custom AI model integrations

### Automation
- Scheduled recipe suggestions
- Auto-tagging based on content
- Backup automation
- Integration with observability tools

## UI/UX Details

### Design System
- **Typography**: Inter (body), Nunito (headings)
- **Color Palette**:
  - Primary: Turquoise (#1CCACB)
  - Accent: Cookie beige (#E8D3B0)
  - Text: Navy (#1D2935)
  - Background: Cream (#FDF6ED)
  - Secondary: Stone (#A9B0C4)
- **Components**:
  - Rounded corners (16px-32px)
  - Soft shadows (0 10px 40px rgba)
  - Pills/chips for tags
  - Gradient overlays on images

### Interactions
- **Animations**:
  - Smooth transitions (0.3s ease)
  - Hover effects (translateY, scale)
  - Typing indicators with animated dots
  - "Confetti crumb" animation on keeper recipes
  - Pulse animation on CTA buttons
- **Feedback**:
  - Loading states
  - Success/error toasts
  - Live typing indicators
  - Progress indicators for exports

### Accessibility
- ARIA labels on all interactive elements
- Keyboard navigation support
- Focus visible states
- Screen reader friendly
- Color contrast compliance (WCAG AA)

## Security Considerations

### Data Protection
- Encrypted API keys in database
- HTTPS required for all connections
- Optional database encryption at rest
- Secure session management
- CSRF protection

### API Security
- Rate limiting per user/IP
- API key rotation
- Input validation and sanitization
- SQL injection prevention
- XSS protection

### Privacy
- No telemetry by default
- Optional analytics (user consent)
- Data export anytime
- Account deletion support
- GDPR compliance ready

## Development Roadmap

### Phase 1: MVP (Core Features)
- [ ] Basic chat interface
- [ ] Thread management (create, list, delete)
- [ ] Single AI provider integration (Anthropic or OpenAI)
- [ ] SQLite storage
- [ ] Recipe saving (basic)
- [ ] Docker deployment

### Phase 2: Essential Features
- [ ] Multi-provider support (Anthropic, OpenAI, Ollama)
- [ ] Recipe versioning
- [ ] Import/export (Markdown)
- [ ] Thread tagging and pinning
- [ ] Configuration UI
- [ ] User authentication

### Phase 3: Advanced Features
- [ ] Smart stuck assistant
- [ ] Recipe filtering and search
- [ ] PDF export
- [ ] PostgreSQL support
- [ ] Admin panel
- [ ] API quotas and rate limiting

### Phase 4: Polish & Extensibility
- [ ] Plugin system
- [ ] Webhook support
- [ ] Advanced search
- [ ] Bulk operations
- [ ] Mobile optimization
- [ ] API documentation

## Success Metrics
- Recipe save/retrieval speed
- AI response latency
- User retention rate
- Export success rate
- System uptime
- API error rate

## Community & Support
- GitHub repository for issues and contributions
- Discord/Matrix for community discussion
- Security disclosure process
- Documentation site
- Example recipes and prompts

## License & Distribution
- Open source (MIT/Apache 2.0 recommended)
- Docker Hub for container images
- NPM/PyPI for libraries
- GitHub releases for binaries

## Tech Stack Recommendations

### Option 1: Full JavaScript
- **Frontend**: React + TypeScript + Tailwind CSS
- **Backend**: Node.js + Express + TypeScript
- **Database**: PostgreSQL + Prisma ORM
- **AI SDK**: Vercel AI SDK or LangChain.js

### Option 2: Python Backend
- **Frontend**: React + TypeScript + Tailwind CSS
- **Backend**: FastAPI + Python
- **Database**: PostgreSQL + SQLAlchemy
- **AI SDK**: LangChain Python

### Option 3: Modern Stack
- **Frontend**: SvelteKit or Next.js
- **Backend**: tRPC or GraphQL
- **Database**: PostgreSQL + Drizzle ORM
- **AI SDK**: Vercel AI SDK

## Next Steps
1. Choose tech stack
2. Set up project structure
3. Design database schema
4. Implement authentication
5. Build chat interface
6. Integrate first AI provider
7. Add recipe management
8. Create Docker deployment
9. Write documentation
10. Launch MVP
