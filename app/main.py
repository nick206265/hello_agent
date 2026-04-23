from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Simple Python Server",
    description="A simple Python server using FastAPI and Uvicorn with Swagger documentation",
    version="1.0.0"
)

# Include API routes
app.include_router(router)

@app.get("/")
async def root():
    return {"message": "Welcome to the Simple Python Server!"}