from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# Allow CORS for the React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CodeSubmission(BaseModel):
    code: str
    mission_id: int

@app.get("/")
def read_root():
    return {"status": "Backend is running!"}

@app.post("/submit")
def submit_code(submission: CodeSubmission):
    # TODO: Safely execute the code and compare outputs
    return {"status": "success", "message": "Code received"}
