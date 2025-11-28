from fastapi import APIRouter
from app.services.estimation.mock_estimation import generate_mock_estimate

router = APIRouter()

@router.post("/calculate")
async def calculate_estimate(damage_data: dict):
    """
    Generates an estimate.
    Input: { "damage_analysis": ["Front Bumper", "Headlight"] }
    """
    return generate_mock_estimate(damage_data)
