# ResolveAI API Specifications

This document outlines the REST API endpoints structure designed for the **ResolveAI** Complaint Management System.

---

## Base Path
- Local Dev Environment: `http://localhost:8000`
- API Gateway Proxy Path: `/api` (Proxied in Vite to port 8000)

---

## 1. Authentication (`/auth`)

### POST `/auth/login`
Authenticates a user and issues a JWT token.
- **Request Body**:
  ```json
  {
    "username": "user@example.com",
    "password": "securepassword123"
  }
  ```
- **Response (200 OK)**:
  ```json
  {
    "access_token": "eyJhbGciOi...",
    "token_type": "bearer"
  }
  ```

---

## 2. User Management (`/users`)

### GET `/users/me`
Retrieves current authenticated user profile.
- **Headers**: `Authorization: Bearer <token>`
- **Response (200 OK)**:
  ```json
  {
    "id": "e4b2d3d9-9524-4f9e-ad38-04f7bf676db7",
    "email": "user@example.com",
    "first_name": "Jane",
    "last_name": "Doe",
    "role": "Customer"
  }
  ```

---

## 3. Complaints (`/complaints`)

### GET `/complaints`
Retrieves list of complaints (filtered by role constraints: customer sees own tickets, technician sees assigned tickets, admin sees all).
- **Headers**: `Authorization: Bearer <token>`
- **Response (200 OK)**:
  ```json
  [
    {
      "id": "a9a85702-8610-4d43-85ec-08e1e7790b20",
      "title": "Air conditioning unit leaking water",
      "status": "Assigned",
      "priority": "High",
      "created_at": "2026-06-26T13:07:09Z"
    }
  ]
  ```

### POST `/complaints`
Creates a new complaint.
- **Headers**: `Authorization: Bearer <token>`
- **Request Body**:
  ```json
  {
    "title": "AC unit leaking water",
    "description": "The indoor unit is dripping water down the wall.",
    "priority": "High"
  }
  ```
- **Response (201 Created)**:
  ```json
  {
    "id": "a9a85702-8610-4d43-85ec-08e1e7790b20",
    "title": "AC unit leaking water",
    "description": "The indoor unit is dripping water down the wall.",
    "status": "Open",
    "priority": "High",
    "customer_id": "e4b2d3d9-9524-4f9e-ad38-04f7bf676db7",
    "created_at": "2026-06-26T13:07:09Z"
  }
  ```

---

## 4. Technicians (`/technicians`)

### GET `/technicians`
Retrieves all technician status summaries (Admin only).
- **Headers**: `Authorization: Bearer <token>`
- **Response (200 OK)**:
  ```json
  [
    {
      "technician_id": "b1b827e8-e506-444f-a496-51d02c918ff8",
      "first_name": "Bob",
      "last_name": "Smith",
      "specialization": "HVAC",
      "status": "Available",
      "assigned_tickets_count": 2
    }
  ]
  ```

---

## 5. AI Operations (`/ai` - Future Scope)

### POST `/ai/analyze-complaint`
Sends a complaint payload to extract summary, priority, and department routing classification.
- **Headers**: `Authorization: Bearer <token>`
- **Request Body**:
  ```json
  {
    "complaint_id": "a9a85702-8610-4d43-85ec-08e1e7790b20"
  }
  ```
- **Response (200 OK)**:
  ```json
  {
    "suggested_priority": "High",
    "category": "HVAC / Air Conditioning",
    "sentiment": "Frustrated",
    "suggested_technician_specialization": "HVAC"
  }
  ```
