from fastapi.middleware.cors import CORSMiddleware

from fastapi import FastAPI

from app.db.session import engine
from app.db.base import Base

# IMPORT MODELS (so tables get created)
from app.models.user import User
from app.models.profile import Profile
from app.models.stage import UserStage
from app.models.university import University
from app.models.task import AITask
from app.models.shortlisted_university import ShortlistedUniversity
from app.api import university_search


# IMPORT ROUTERS
from app.api import auth
from app.api import dashboard
from app.api import onboarding
from app.api import universities
from app.api import shortlist
from app.api import tasks
from app.api import counsellor
from app.api import debug







# 👇 CREATE APP FIRST (THIS WAS THE ISSUE)
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="AI Counsellor API")

app.add_middleware(
    CORSMiddleware,
     allow_origins=[
        "http://localhost:5173",
        "https://aicouns.netlify.app",
        "https://ai-counsellor-frontend-gules.vercel.app"
    ],  # frontend
   
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(dashboard.router)
# CREATE TABLES
Base.metadata.create_all(bind=engine)

# REGISTER ROUTERS
app.include_router(auth.router)

app.include_router(debug.router)
app.include_router(onboarding.router)
app.include_router(universities.router)
app.include_router(shortlist.router)
app.include_router(tasks.router)
app.include_router(counsellor.router)
app.include_router(university_search.router)


from app.api import profile

app.include_router(profile.router)

@app.get("/")
def root():
    return {"status": "AI Counsellor backend running"}
