from fastapi import FastAPI, APIRouter
from fastapi.responses import RedirectResponse
from starlette.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

api_router = APIRouter(prefix="/api")

@api_router.get("/")
async def root():
    return {"message": "Trinity Neuro Hospital API - Please visit the frontend"}

@api_router.get("/health")
async def health():
    return {"status": "healthy"}

app.include_router(api_router)

@app.get("/")
async def redirect_root():
    return RedirectResponse(url="/api")
