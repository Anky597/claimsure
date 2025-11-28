import json
import random
from faker import Faker
from datetime import datetime, timedelta

fake = Faker()

class SignalsService:
    
    @staticmethod
    def get_client_history(client_id: str):
        """
        Generates synthetic client data including vehicle info and claims history.
        """
        vehicle_makes = ["Toyota", "Honda", "Ford", "BMW", "Tesla", "Hyundai"]
        
        vehicle_info = {
            "vin": fake.vin(),
            "make": random.choice(vehicle_makes),
            "model": fake.word().capitalize(), 
            "year": random.randint(2010, 2024),
            "license_plate": fake.license_plate()
        }

        claims_history = []
        num_claims = random.randint(0, 3) 

        for _ in range(num_claims):
            claim_date = fake.date_between(start_date='-5y', end_date='today')
            claim_amount = round(random.uniform(500.0, 25000.0), 2)
            
            reimbursement = 0
            status = random.choice(["Settled", "Rejected", "In Progress"])
            
            if status == "Settled":
                reimbursement = round(claim_amount * random.uniform(0.8, 1.0), 2)
            
            claim = {
                "claim_id": fake.uuid4(),
                "date": str(claim_date),
                "type": random.choice(["Collision", "Theft", "Natural Disaster", "Third-party liability"]),
                "description": fake.sentence(),
                "claim_amount_usd": claim_amount,
                "reimbursed_amount_usd": reimbursement,
                "status": status
            }
            claims_history.append(claim)

        data = {
            "client_id": client_id,
            "profile": {
                "full_name": fake.name(),
                "email": fake.email(),
                "phone": fake.phone_number(),
                "address": fake.address().replace('\n', ', '),
                "policy_number": f"POL-{random.randint(100000, 999999)}"
            },
            "vehicle_details": vehicle_info,
            "accident_history": claims_history,
            "risk_score": random.randint(1, 100)  
        }
        return data

    @staticmethod
    def get_grounding_data(location: str, date: str):    
        """
        Generates synthetic weather and road condition data.
        """
        weather_types = ["Sunny", "Partly Cloudy", "Overcast", "Rainy", "Stormy", "Snowy", "Foggy"]
        condition = random.choice(weather_types)
        
        temperature_c = 0
        visibility_km = 10.0
        road_surface = "Dry"
        precipitation_mm = 0.0
        wind_speed_kmh = random.randint(0, 20)

        if condition in ["Sunny", "Partly Cloudy"]:
            temperature_c = random.randint(15, 35)
        elif condition == "Overcast":
            temperature_c = random.randint(10, 25)
        elif condition in ["Rainy", "Stormy"]:
            temperature_c = random.randint(5, 25)
            visibility_km = random.uniform(2.0, 8.0)
            road_surface = "Wet"
            precipitation_mm = round(random.uniform(5.0, 50.0), 1)
            wind_speed_kmh = random.randint(20, 60)
        elif condition == "Snowy":
            temperature_c = random.randint(-15, 2)
            visibility_km = random.uniform(0.5, 4.0)
            road_surface = random.choice(["Icy", "Slush", "Snow Covered"])
            precipitation_mm = round(random.uniform(1.0, 20.0), 1)
        elif condition == "Foggy":
            temperature_c = random.randint(5, 15)
            visibility_km = random.uniform(0.1, 1.0)
            road_surface = "Damp"

        return {
            "location": location,
            "timestamp": date,
            "meteorological_data": {
                "condition": condition,
                "temperature_celsius": temperature_c,
                "temperature_fahrenheit": int((temperature_c * 9/5) + 32),
                "wind_speed_kmh": wind_speed_kmh,
                "visibility_km": round(visibility_km, 1),
                "precipitation_mm": precipitation_mm,
                "is_severe_weather": condition in ["Stormy", "Snowy"]
            },
            "ground_conditions": {
                "road_surface_condition": road_surface,
                "traffic_impact_level": "High" if condition in ["Snowy", "Foggy"] else "Normal"
            }
        }

    @staticmethod
    def get_police_report(claim_id: str):
        """
        Generates a realistic Police Accident Report (PAR).
        """
        report_date = fake.date_time_between(start_date='-2y', end_date='now')
        incident_time = report_date - timedelta(minutes=random.randint(20, 120))
        
        report_id = f"POL-{fake.state_abbr()}-{random.randint(10000, 99999)}"
        officer_name = fake.name()
        badge_number = random.randint(100, 999)

        crash_types = ["Rear-end collision", "Side-impact (T-bone)", "Single vehicle run-off", "Head-on collision", "Sideswipe"]
        selected_crash = random.choice(crash_types)

        factors = ["Failure to yield right of way", "Following too closely", "Distracted driving", "Speeding", "DUI", "Animal on roadway"]
        primary_factor = random.choice(factors)

        party_1 = {
            "unit_number": 1,
            "type": "Driver",
            "name": fake.name(),
            "citation_issued": "Yes" if random.random() > 0.5 else "No",
            "vehicle": {
                "make": random.choice(["Toyota", "Ford", "Chevrolet", "Nissan"]),
                "model": fake.word().capitalize(),
                "damage_area": random.choice(["Front Bumper", "Rear Bumper", "Driver Side Door"]),
                "towed": random.choice([True, False])
            }
        }

        party_2 = {
            "unit_number": 2,
            "type": "Driver",
            "name": fake.name(),
            "citation_issued": "No",
            "vehicle": {
                "make": random.choice(["Honda", "BMW", "Tesla", "Hyundai"]),
                "model": fake.word().capitalize(),
                "damage_area": random.choice(["Rear Bumper", "Passenger Side", "Undercarriage"]),
                "towed": random.choice([True, False])
            }
        }

        narrative = (
            f"Unit 1 was traveling Northbound on {fake.street_name()}. "
            f"Unit 2 was traveling Northbound directly ahead. "
            f"Unit 1 failed to control speed and collided with {party_2['vehicle']['damage_area']} of Unit 2. "
            f"Driver of Unit 1 stated: '{primary_factor}'. "
            f"Weather conditions at scene were observed as clear."
        )

        return {
            "report_id": report_id,
            "related_claim_id": claim_id,
            "filing_details": {
                "date_filed": report_date.strftime("%Y-%m-%d %H:%M:%S"),
                "agency": f"{fake.city()} Police Department",
                "officer": {"name": f"Ofc. {officer_name}", "badge": badge_number}
            },
            "incident_details": {
                "date_of_incident": incident_time.strftime("%Y-%m-%d %H:%M:%S"),
                "location": f"{fake.street_address()}, {fake.city()}, {fake.state_abbr()}",
                "crash_type": selected_crash,
                "road_surface": random.choice(["Dry", "Wet", "Icy"])
            },
            "units_involved": [party_1, party_2],
            "findings": {
                "primary_contributing_factor": primary_factor,
                "at_fault_unit": 1
            },
            "narrative_report": narrative
        }

    @staticmethod
    def get_hospital_report(claim_id: str):
        """
        Generates a synthetic hospital admission/discharge report.
        """
        admission_date = fake.date_time_between(start_date='-1y', end_date='now')
        discharge_date = admission_date + timedelta(days=random.randint(1, 14))
        
        hospital_name = f"{fake.city()} General Hospital"
        patient_name = fake.name()
        
        injuries = [
            {"diagnosis": "Cervical Strain (Whiplash)", "icd_10": "S13.4XXA", "severity": "Moderate"},
            {"diagnosis": "Fractured Clavicle", "icd_10": "S42.001A", "severity": "Severe"},
            {"diagnosis": "Contusion of Chest Wall", "icd_10": "S20.219A", "severity": "Mild"},
            {"diagnosis": "Concussion without Loss of Consciousness", "icd_10": "S06.0X0A", "severity": "Moderate"}
        ]
        
        selected_injuries = random.sample(injuries, k=random.randint(1, 2))
        
        treatments = []
        total_cost = 0.0
        
        for injury in selected_injuries:
            cost = round(random.uniform(500.0, 5000.0), 2)
            total_cost += cost
            treatments.append({
                "procedure": f"Treatment for {injury['diagnosis']}",
                "cpt_code": str(random.randint(10000, 99999)),
                "cost_usd": cost,
                "notes": "Patient responded well to treatment."
            })
            
        return {
            "report_id": f"MED-{random.randint(100000, 999999)}",
            "claim_id": claim_id,
            "facility": {
                "name": hospital_name,
                "address": fake.address().replace('\n', ', '),
                "npi_number": str(random.randint(1000000000, 9999999999))
            },
            "patient": {
                "name": patient_name,
                "dob": fake.date_of_birth(minimum_age=18, maximum_age=80).strftime("%Y-%m-%d"),
                "mrn": f"MRN-{random.randint(10000, 99999)}"
            },
            "admission_details": {
                "admission_date": admission_date.strftime("%Y-%m-%d %H:%M:%S"),
                "discharge_date": discharge_date.strftime("%Y-%m-%d %H:%M:%S"),
                "type": "Emergency"
            },
            "clinical_findings": {
                "diagnoses": selected_injuries,
                "chief_complaint": "Patient complains of pain following MVA."
            },
            "treatment_log": treatments,
            "financial_summary": {
                "total_billed": round(total_cost, 2),
                "insurance_adjustments": round(total_cost * 0.4, 2),
                "patient_responsibility": round(total_cost * 0.1, 2)
            }
        }
