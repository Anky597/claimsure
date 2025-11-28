from fastapi import APIRouter, BackgroundTasks
from app.services.intelligence.signals import SignalsService
from app.services.intelligence.llm_analyzer import analyze_claim
from datetime import datetime

router = APIRouter()

@router.post("/analyze")
async def analyze_claim_endpoint(claim_data: dict):
    """
    Analyzes a claim.
    Expected Payload:
    {
        "user_submission": { ... },
        "location": "New York, NY",
        "date": "2023-12-15 14:30:00"
    }
    """
    user_submission = claim_data.get("user_submission")
    location = claim_data.get("location")
    date = claim_data.get("date", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    
    # 1. Fetch Grounding Data
    grounding_data = SignalsService.get_grounding_data(location, date)
    
    # 2. Run Analysis
    result = analyze_claim(user_submission, grounding_data)
    
    return {
        "status": "completed",
        "grounding_used": grounding_data,
        "analysis_result": result
    }

@router.get("/history/{client_id}")
async def get_history(client_id: str):
    return SignalsService.get_client_history(client_id)
