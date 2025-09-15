from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict
from agents.content_analyzer import ContentAnalyzerAgent
from agents.fact_checker import FactCheckerAgent

app = FastAPI(title="AI Anti-Disinformation Guardian")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite's default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize agents
content_agent = ContentAnalyzerAgent()
fact_agent = FactCheckerAgent()

class ContentRequest(BaseModel):
    content: str
    source: str = "user"

class AnalysisResponse(BaseModel):
    content_analysis: Dict
    fact_check_results: List[Dict]
    risk_score: int

@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_content(request: ContentRequest):
    # Analyze content for misinformation risk
    content_result = content_agent.analyze_content(request.content, request.source)
    # Simple claim extraction (split by '.')
    claims = [s.strip() for s in request.content.split('.') if len(s.strip()) > 8]
    fact_results = [fact_agent.verify_claim(c) for c in claims][:5]  # Check up to 5 claims
    risk = max(content_result.get("risk_score", 0),  # Use higher of content or fact risk
               max((3 if f.get("verification") == "DEBUNKED" else 1 for f in fact_results), default=0))
    return AnalysisResponse(
        content_analysis=content_result,
        fact_check_results=fact_results,
        risk_score=risk
    )

@app.get("/")
async def root():
    return {"message": "AI Anti-Disinformation Guardian is running."}

@app.get("/a2a_status")
async def a2a_status():
    """Endpoint for A2A protocol status check"""
    return {
        "status": "active",
        "agents": ["content_analyzer", "fact_checker"],
        "protocols": ["analyze", "verify"]
    }
