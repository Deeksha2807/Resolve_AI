# ResolveAI System Architecture

This document describes the design patterns, architecture boundaries, and technology integration plans for the **ResolveAI** Complaint Management System.

---

## 1. System Topology

```mermaid
graph TD
    Client[React Frontend Single-Page App] -->|HTTPS / API Requests| Gateway[FastAPI Backend Server]
    Gateway -->|ORM / SQL| Postgres[(PostgreSQL Database)]
    Gateway -.->|Future APIs / SDKs| AIService[Gemini/AI Agent Service]
```

---

## 2. Frontend Architecture (Vite + React + TS)

The React client utilizes a modular and feature-based architecture pattern:

*   **Pages (`/pages`)**: Root container components mapping directly to user routes.
*   **Components (`/components`)**: Reusable widgets (buttons, tables, inputs). Keep these presentational where possible.
*   **Layouts (`/layouts`)**: Outer shell navigation containers wrapping pages (e.g. `AuthLayout` vs `DashboardLayout`).
*   **Services (`/services`)**: Data abstraction layer mapping network API clients (using Axios).
*   **Hooks (`/hooks`)**: Reusable custom React hooks capturing stateful components (`useAuth`).
*   **Context (`/context`)**: Global app configuration and state managers (e.g., Active authentication session state).

---

## 3. Backend Architecture (FastAPI + SQLAlchemy)

The backend uses a hybrid modular layout combining **domain-specific packages** (containing specific domain routes) and **global technical concerns**:

### Domain-Specific Modules (Folders)
- `auth`: Credentials verification, token encryption, and password policy.
- `users`: User record tracking, profile updates, and role designations.
- `complaints`: Operations around creation, tracking, status changes, and user assignment.
- `technicians`: Profile metadata tracking status availability, and geolocations.
- `admin`: Operational controls, bulk updates, reporting tables, and system adjustments.
- `ai`: Interface patterns for classification, semantic search, and summary actions.

### Shared Layer Modules
- `models`: SQLAlchemy tables defining relationships and tables.
- `routes`: Registers domain-specific route nodes onto the core FastAPI app instance.
- `schemas`: Pydantic input models (validators) and output serializable mappings.
- `services`: Common logic functions separating controller route operations from DB ORM executions.
- `utils`: Shared functionality (logging formats, date utilities, cryptos).
- `config`: Environment validation schema utilizing Pydantic Settings.

---

## 4. Conceptual Data Schema

```mermaid
erDiagram
    USER {
        uuid id PK
        string email UK
        string password_hash
        string first_name
        string last_name
        string role "Admin, Technician, Customer"
        timestamp created_at
    }
    COMPLAINT {
        uuid id PK
        uuid customer_id FK
        string title
        text description
        string status "Open, Assigned, Resolved, Closed"
        string priority "Low, Medium, High, Urgent"
        uuid assigned_technician_id FK
        timestamp created_at
    }
    TECHNICIAN_PROFILE {
        uuid id PK
        uuid user_id FK,UK
        string specialization
        string status "Available, Busy, Offline"
    }
    COMPLAINT_TIMELINE {
        uuid id PK
        uuid complaint_id FK
        string action_type
        text message
        uuid performed_by_id FK
        timestamp created_at
    }

    USER ||--o| TECHNICIAN_PROFILE : "has profile"
    USER ||--o{ COMPLAINT : "submits"
    TECHNICIAN_PROFILE ||--o{ COMPLAINT : "gets assigned to"
    COMPLAINT ||--|{ COMPLAINT_TIMELINE : "logs events"
    USER ||--o{ COMPLAINT_TIMELINE : "performs actions"
```
