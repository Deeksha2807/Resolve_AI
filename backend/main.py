from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from backend.config.database import Base, engine
from backend.routes import auth, users, complaints, technicians, analytics

# Bootstrap database tables from SQLAlchemy models
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="ResolveAI API",
    description="Production-Ready AI Complaint Management System Backend",
    version="1.0.0",
)

# Enable CORS for frontend local development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount routing nodes
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(complaints.router)
app.include_router(technicians.router)
app.include_router(analytics.router)

@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "ResolveAI Backend",
        "version": "1.0.0"
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
