from fastapi import FastAPI
from fastapi.responses import FileResponse
from app.api.routes import router

app = FastAPI(
    title="Questionnaire API",
    description="A questionnaire backend API with question management and answer storage",
    version="1.0.0"
)

# Include API routes
app.include_router(router)

@app.get("/")
async def root():
    return FileResponse("frontend/pure-html/index.html")
