import json

def parse_llm_response(response_text):
    try:
        return json.loads(response_text)
    except Exception:
        return {
            "candidate_name": "Unknown",
            "matching_skills": [],
            "missing_skills": [],
            "experience_score": 0,
            "education_score": 0,
            "recommendation": "Unknown",
            "reason": response_text
        }