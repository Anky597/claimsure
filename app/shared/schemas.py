from pydantic import BaseModel
from typing import List, Optional, Any

# --- Ingestion Schemas ---
class UploadResponse(BaseModel):
    status: str
    file_id: str
    case_id: str
    message: str

# --- Intelligence Schemas ---
class AnalysisRequest(BaseModel):
    user_submission: dict
    location: str
    date: Optional[str] = None

class AnalysisResult(BaseModel):
    reasoning_behind_score: str
    score: int
    damage_analysis: Optional[List[str]] = None

# --- Estimation Schemas ---
class EstimateItem(BaseModel):
    part_name: str
    part_number: str
    price: float
    availability: str

class EstimateSummary(BaseModel):
    subtotal: float
    tax: float
    total: float

class EstimateResponse(BaseModel):
    estimate_id: str
    line_items: List[EstimateItem]
    labor: dict
    summary: EstimateSummary
