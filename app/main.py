from fastapi import FastAPI
from fastapi import HTTPException
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.database import engine
app = FastAPI(
    title="Task Management API",
    description="Secure CI/CD and IaC on Amazon ECS Fargate",
    version="0.1.0"
)


@app.get("/")
def root():
    return {"message": "Task Management API"}

### defines http get endpoint
@app.get("/health/live") 
def liveness():
    return {"status": "healthy"}


@app.get("/version")
def version():
    return {"version": app.version}
@app.get("/health/ready")
def readiness():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {"status": "ready"}

    except SQLAlchemyError:
        raise HTTPException(
            status_code=503,
            detail="Database unavailable"
        )