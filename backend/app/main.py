from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import users, auth

app = FastAPI(title="Macronata Academy API")

origins = ["http://localhost:3000"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Connect the routers
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])

@app.get("/")
def read_root():
    return {"status": "Legendary", "message": "Macronata Backend Online"}