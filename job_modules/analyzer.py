import json
import re
from openai import OpenAI
from config.settings import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


def extract_json(text: str):
    text = re.sub(r"```json|```", "", text).strip()
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group(0)
    return text


def analyze(text: str) -> dict:
    prompt = f"""
Analyse cette offre d'emploi et retourne UNIQUEMENT un JSON valide.

IMPORTANT :
- Aucun texte autour
- Pas de ```json
- Tous les champs DOIVENT être présents

Format :
{{
  "summary": "...",
  "skills": ["..."],
  "soft_skills": ["..."],
  "application_mode": "email ou platform",
  "email": "... ou null",
  "match_score": 0-100,
  "match_reason": "..."
}}

Offre :
{text}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "Tu es un expert en recrutement."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    content = response.choices[0].message.content

    try:
        clean_json = extract_json(content)
        data = json.loads(clean_json)

        return {
            "summary": data.get("summary", ""),
            "skills": data.get("skills", []),
            "soft_skills": data.get("soft_skills", []),
            "application_mode": data.get("application_mode", "unknown"),
            "email": data.get("email", None),
            "match_score": data.get("match_score", 0),
            "match_reason": data.get("match_reason", "")
        }

    except Exception as e:
        print("ERREUR PARSING :", content)

        return {
            "summary": "Erreur parsing",
            "skills": [],
            "soft_skills": [],
            "application_mode": "unknown",
            "email": None,
            "match_score": 0,
            "match_reason": "Erreur parsing"
        }