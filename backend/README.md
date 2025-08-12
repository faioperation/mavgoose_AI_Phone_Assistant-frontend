# AI Phone Assistant Backend

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Django](https://img.shields.io/badge/Django-6.0-092e20?style=flat&logo=django)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/DRF-3.16-ff1709?style=flat&logo=django)](https://www.django-rest-framework.org/)

A robust, multi-tenant Django-based backend for an AI-powered phone assistant. This project is designed to automate customer interactions, manage appointments, and handle call routing using state-of-the-art AI models and voice services.

## 🚀 Key Features

- **Multi-Tenant Architecture**: Support for multiple stores/businesses, each with its own configurations. 
- **AI-Powered Conversations**: Integration with OpenAI (GPT-4, GPT-3.5) for natural language understanding.
- **Voice & Speech Services**:
  - **TTS (Text-to-Speech)**: Google TTS, Eleven Labs, and Amazon Polly support.
  - **STT (Speech-to-Text)**: Google Speech-to-Text, Azure Speech, and AWS Transcribe.
- **Appointment Management**: Full-featured scheduling system for booking and managing customer appointments.
- **Call Handling**: Logic for call logging, call transfers, and automated routing.
- **Customizable AI Behavior**: Fine-tune AI personality and instructions per store.
- **Secure Authentication**: JWT-based authentication using `djangorestframework-simplejwt`.
- **API Documentation**: Interactive Swagger and ReDoc documentation.
- **Payment Integration**: Stripe support for handling transactions.

## 🛠️ Tech Stack

- **Framework**: Django 6.0
- **API**: Django REST Framework (DRF)
- **Database**: SQLite (Development) / PostgreSQL (Production ready)
- **AI Models**: OpenAI API (GPT-4/3.5)
- **Voice Providers**: Google Cloud, Eleven Labs, AWS Polly
- **Auth**: SimpleJWT
- **Docs**: DRF-Yasg / DRF-Spectacular (Swagger)
- **Static Hosting**: WhiteNoise
- **Automation**: Playwright

## 📂 Project Structure

```text
├── AI_PHONE_ASSISTANT/   # Project configuration and settings
├── accounts/             # Custom user models and authentication logic
├── ai_api_key/           # Management of AI service keys and model configs
├── ai_behavior/          # AI personality and instruction management
├── api/                  # Core API endpoints and logic
├── appointments/         # Appointment scheduling system
├── callLogs/             # Voice interaction logging
├── call_transfer/        # Human-handoff and routing logic
├── notifications/        # Alert and messaging system
├── price_list/           # Product and service pricing management
├── store/                # Multi-tenant store/business management
├── manage.py             # Django project manager
└── requirements.txt      # Project dependencies
```

## ⚙️ Installation & Setup

### Prerequisites

- Python 3.10+
- pip (Python package manager)

### Step-by-Step Guide

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Aru-01/mavgoose_AI_Phone_Assistant_backend
   cd ai-phone-assistant-backend
   ```

2. **Create a Virtual Environment**:
   ```bash
   python -m venv .venv
   # Activate on Windows:
   .venv\Scripts\activate
   # Activate on macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Variables**:
   Create a `.env` file in the root directory and add the following (referencing `settings.py`):
   ```env
   ALLOWED_HOSTS=127.0.0.1,localhost
   CORS_ALLOWED_ORIGINS=http://localhost:3000
   SECRET_KEY=your_django_secret_key
   DEBUG=True

   # Email Configuration
   EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
   EMAIL_HOST=smtp.yourmail.com
   EMAIL_PORT=587
   EMAIL_USE_TLS=True
   EMAIL_HOST_USER=your_email@example.com
   EMAIL_HOST_PASSWORD=your_email_password
   ```

5. **Run Migrations**:
   ```bash
   python manage.py migrate
   ```

6. **Create Superuser**:
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the Server**:
   ```bash
   python manage.py runserver
   ```

## 📖 Usage

- **API Root**: `http://127.0.0.1:8000/api/`
- **Admin Dashboard**: `http://127.0.0.1:8000/admin/`
- **Swagger Documentation**: `http://127.0.0.1:8000/swagger/`
- **ReDoc Documentation**: `http://127.0.0.1:8000/redoc/`

## 📝 Important Notes

- Ensure you have valid API keys for OpenAI and voice providers configured in the database via the Admin panel or API.
- For production, change `DEBUG=False` and configure a robust database like PostgreSQL.
- The project uses `WhiteNoise` for serving static files efficiently.

---

Built with passion by **[Arif](https://www.linkedin.com/in/aru01)** 🖤💻
