# GenAI Job Description Analyzer

A Python CLI tool that uses **Google Gemini (`google-genai`)** and **Pydantic** to extract structured JSON insights (role title, required skills, experience level, and actionable tips) from raw job descriptions.

## Features
- **Strict Structured Outputs:** Enforces JSON schema validation using Pydantic `BaseModel`.
- **Deterministic Extraction:** Uses `temperature=0.0` and targeted system instructions to minimize hallucinations.
- **Secure Credential Management:** Loads API keys safely via environment variables (`python-dotenv` and `.gitignore`).
- **Resilient API Handling:** Includes retry logic for transient server errors (`503 UNAVAILABLE`).

## Tech Stack
- Python 3.x
- `google-genai` (Gemini 3.5 Flash Lite)
- Pydantic
- `python-dotenv`

## Setup & Usage
1. Clone the repo:
   ```bash
   git clone [https://github.com/HarshithGunupudi/genai-jd-analyzer.git](https://github.com/HarshithGunupudi/genai-jd-analyzer.git)
   cd genai-jd-analyzer