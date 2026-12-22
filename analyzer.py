import os
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# 1. Load API key safely from .env
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 2. Define Strict Schema using Pydantic
class JobAnalysis(BaseModel):
    role_title: str = Field(description="Exact job title mentioned in the text")
    required_skills: list[str] = Field(description="Key technical skills required")
    experience_years: str = Field(description="Years of experience required, or 'Fresher/Not specified'")
    match_tips: list[str] = Field(description="3 concise, actionable tips to crack this role")

def analyze_jd(jd_text: str) -> JobAnalysis:
    system_instruction = (
        "You are an expert technical recruiter and data extractor. "
        "Extract ONLY factual information present in the job description. "
        "Do not invent skills or experience not mentioned."
    )

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=jd_text,
        config=types.GenerateContentConfig(
            system_instruction=system_instruction,
            temperature=0.0,  # Deterministic extraction
            response_mime_type="application/json",
            response_schema=JobAnalysis,  # Enforces Pydantic schema
        ),
    )

    # Validate & parse JSON string directly into Pydantic object
    return JobAnalysis.model_validate_json(response.text)

if __name__ == "__main__":
    sample_jd = """
    We are hiring a Python & AI Developer Intern to build REST APIs using FastAPI,
    work with OpenCV/YOLO for computer vision pipelines, and integrate LLMs using
    Pydantic and RAG. 0-1 years of experience. Good problem-solving skills required.
    """

    result = analyze_jd(sample_jd)
    print("\n--- Structured Output ---")
    print(result.model_dump_json(indent=2))