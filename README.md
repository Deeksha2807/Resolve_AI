# ResolveAI - AI Complaint Management System Foundation

This is a production-ready, full-stack foundation for the ResolveAI Complaint Management System.

## Architecture Overview

ResolveAI is designed with a modern service-oriented and modular structure:

- **Frontend**: A high-performance SPA built with React 18, TypeScript, Tailwind CSS, and Vite.
- **Backend**: An asynchronous, high-concurrency API built with FastAPI (Python 3.11+), SQLAlchemy 2.0 ORM, and Pydantic v2 validation.
- **Database**: PostgreSQL for robust relational data integrity.
- **Orchestration**: Docker Compose manages local multi-container environments.

## Directory Structure

```text
ResolveAI/
├── backend/            # FastAPI python application
├── frontend/           # React + TS + Tailwind SPA
├── database/           # DB schema definitions and config scripts
├── docs/               # System and API specifications
└── docker/             # Supplementary docker environments
```

## Getting Started

### Prerequisites

- Docker and Docker Compose installed.
- Node.js (v18+) and Python (v3.11+) for local development.

### Running with Docker Compose

1. Clone or navigate to the repository.
2. Run the compose environment:
   ```bash
   docker-compose up --build
   ```
3. Access the services:
   - Frontend: `http://localhost:5173`
   - FastAPI Backend: `http://localhost:8000`
   - API Documentation: `http://localhost:8000/docs` (Swagger UI)
   - PostgreSQL DB: `localhost:5432`

### Local Development (Without Docker)

#### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run the development server:
   ```bash
   uvicorn main:app --reload
   ```

#### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install packages:
   ```bash
   npm install
   ```
3. Start the dev server:
   ```bash
   npm run dev
   ```
