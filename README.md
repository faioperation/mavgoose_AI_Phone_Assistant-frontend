# Enterprise README: Mavgoose AI Phone Assistant

Mavgoose AI Phone Assistant is an enterprise-grade solution that acts as an automated voice receptionist for retail stores (specifically repair shops like UBreakiFix). It answers calls, uses Retrieval-Augmented Generation (RAG) to query repair price lists, books appointments via Twilio, logs transcript histories, and handles warm call transfers to live staff.

---

## 1. System Components & Architecture

The application contains three core subsystems:
1. **Frontend Dashboard** ([Vite + React SPA](file:///d:/FAI_Projects/project_29_mavgoose_ai_phone_assistant/frontend)): Interface for managers and technicians to view call logs, sync price sheets, configure AI tone/rules, and manage accounts.
2. **REST API Backend** ([Django](file:///d:/FAI_Projects/project_29_mavgoose_ai_phone_assistant/backend)): The source of truth for store data, schedules, active price lists, and auth tokens.
3. **AI Voice Webhook Handler** ([FastAPI Service](file:///d:/FAI_Projects/project_29_mavgoose_ai_phone_assistant/ai-codebase)): Listens for Twilio webhook calls, transcribes voice in real-time, queries the price list vectorstore using RAG (FAISS), and generates conversational speech output via OpenAI.

For details on the services layout, see [Architecture & Tech Stack Documentation](file:///C:/Users/Night Shift/.gemini/antigravity-ide/brain/9416a63d-c318-43aa-934a-8d081d4431f3/architecture_documentation.md).

---

## 2. Directory Structure

```text
├── ai-codebase/         # FastAPI, LangChain RAG & Twilio caller agent
│   ├── Dockerfile
│   ├── main.py          # FastAPI application server entrypoint
│   ├── rag.py           # RAG retrieval functions (FAISS & OpenAI)
│   └── auth.py          # Authentication routines interfacing Django REST
│
├── backend/             # Django Rest Framework admin & management APIs
│   ├── Dockerfile
│   ├── AI_PHONE_ASSISTANT/ # Project core settings
│   ├── accounts/        # User models & auth endpoints
│   └── fixtures/        # Database seed fixtures
│
├── frontend/            # React SPA Dashboard built with Vite & Tailwind CSS v4
│   ├── Dockerfile
│   ├── src/             # Frontend source components
│   └── nginx.conf       # Custom SPA static routing rules
│
├── docker-compose.yml   # Multi-service container orchestration config
├── docker-compose.dev.yml
├── docker-compose.prod.yml
├── .env.example         # Combined template for environment keys
└── README.md
```

---

## 3. Installation & Quick Start

### Prerequisites
- Docker Engine & Docker Compose
- Node.js 20+ (optional, for local frontend dev)
- Python 3.11+ (optional, for local backend/AI dev)

### Local Docker Compose Dev Environment
To build and start all services in development mode with hot reloading:

1. Copy the environment file template:
   ```bash
   cp .env.example .env
   ```
2. Open `.env` and fill in your keys (e.g. `OPENAI_API_KEY`, `TWILIO_ACCOUNT_SID`, etc.).
3. Start the containers using compose dev override:
   ```bash
   docker compose -f docker-compose.yml -f docker-compose.dev.yml up --build
   ```
4. Access portals:
   - **Frontend Dashboard**: `http://localhost:5173`
   - **Django API Admin**: `http://localhost:8000/admin/`
   - **FastAPI Documentation**: `http://localhost:8001/docs`

### Loading Database Seeds (Django)
You can run migrations and load initial sample pricing data for the shop:
```bash
docker compose exec backend python manage.py migrate
docker compose exec backend python manage.py loaddata fixtures/apple/3_apple_price.json
```

---

## 4. Production Deployment

Deploy in daemon mode utilizing the production configuration:
```bash
docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build
```

For detailed VPS hosting configurations, reverse proxies (Nginx), and SSL certificates, refer to the [Production Deployment Guide](file:///C:/Users/Night Shift/.gemini/antigravity-ide/brain/9416a63d-c318-43aa-934a-8d081d4431f3/deployment_guide.md).
