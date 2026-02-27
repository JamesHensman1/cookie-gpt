from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.routes import chat, threads, recipes, auth

app = FastAPI(
    title="CookieGPT API",
    description="Self-hostable AI baking companion API",
    version="0.1.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(chat.router, prefix="/api/chat", tags=["chat"])
app.include_router(threads.router, prefix="/api/threads", tags=["threads"])
app.include_router(recipes.router, prefix="/api/recipes", tags=["recipes"])

@app.get("/")
async def root():
    return {"message": "CookieGPT API", "version": "0.1.0"}

@app.get("/health")
async def health():
    return {"status": "ok"}
