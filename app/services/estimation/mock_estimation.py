import random
import json

def generate_mock_estimate(damage_analysis: dict) -> dict:
    """
    Generates a mock estimate based on the damage analysis from the LLM.
    """
    
    damaged_parts = damage_analysis.get("damage_analysis", [])
    if not damaged_parts:
        # Fallback if LLM didn't return a list
        damaged_parts = ["Bumper", "Headlight"]
        
    estimate_items = []
    total_parts_cost = 0.0
    
    for part in damaged_parts:
        # Generate a realistic part name and price
        part_name = f"OEM {part} Assembly"
        part_price = round(random.uniform(150.0, 1200.0), 2)
        
        estimate_items.append({
            "part_name": part_name,
            "part_number": f"PT-{random.randint(1000, 9999)}",
            "price": part_price,
            "availability": "In Stock"
        })
        total_parts_cost += part_price
        
    labor_hours = round(len(damaged_parts) * random.uniform(1.5, 4.0), 1)
    labor_rate = 85.0 # $/hr
    labor_cost = round(labor_hours * labor_rate, 2)
    
    subtotal = total_parts_cost + labor_cost
    tax = round(subtotal * 0.08, 2)
    total = round(subtotal + tax, 2)
    
    return {
        "estimate_id": f"EST-{random.randint(10000, 99999)}",
        "line_items": estimate_items,
        "labor": {
            "hours": labor_hours,
            "rate": labor_rate,
            "total": labor_cost
        },
        "summary": {
            "subtotal": subtotal,
            "tax": tax,
            "total": total
        }
    }
