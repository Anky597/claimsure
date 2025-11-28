from app.core.config import settings

client = OpenAI(
    base_url=settings.NVIDIA_BASE_URL,
    api_key=settings.NVIDIA_API_KEY
)

def clean_llm_json(text: str) -> str:
    if not text:
        return ""
    fence_match = re.search(r"```(?:json)?\s*(.*?)```", text, re.DOTALL | re.IGNORECASE)
    if fence_match:
        return fence_match.group(1).strip()
    return text.strip()

def analyze_claim(user_submission: dict, grounding_data: dict) -> dict:
    """
    Analyzes a claim for fraud by comparing user submission against grounding data.
    """
    
    SYSTEM_PROMPT = """
### ROLE
You are an expert Insurance Claims Auditor. Your objective is to detect fraud by validating a user's claim against verified "Grounding Data."

### INPUT DATA
You will be provided with two sets of data:
1. USER_SUBMISSION: The raw data provided by the claimant.
2. GROUNDING_DATA: The verified truth (SynthID metadata, historical records, actual weather).

### VALIDATION LOGIC
1. Image Integrity: If 'synth_id_detected' is True, it is fraud.
2. Environmental Consistency: Compare user description vs. actual weather.
3. Historical Pattern: Check for suspicious claim frequency.
4. Document Consistency: Ensure user story matches police/hospital records.

### OUTPUT FORMAT
You must return ONLY a valid JSON object with no markdown formatting.
{
    "reasoning_behind_score": "A concise explanation citing specific mismatches or confirmations.",
    "score": 0 or 1 (0 = Fraud, 1 = Genuine),
    "damage_analysis": ["List of damaged parts inferred from description"]
}
"""

    user_prompt = f"""
[USER_SUBMISSION]:
{json.dumps(user_submission, indent=2)}

[GROUNDING_DATA]:
{json.dumps(grounding_data, indent=2)}
"""

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.1,
            top_p=0.98
        )
        
        content = response.choices[0].message.content
        cleaned_json = clean_llm_json(content)
        return json.loads(cleaned_json)
        
    except Exception as e:
        print(f"Analysis Error: {e}")
        return {"error": str(e), "score": 0, "reasoning_behind_score": "System Error during analysis"}
