from fastapi import FastAPI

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