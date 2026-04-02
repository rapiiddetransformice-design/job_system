from job_modules.cv_loader import load_cv
from openai import OpenAI
from config.settings import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def generate_letter(analysis: dict, offer_text: str) -> str:
    cv_text = load_cv()

    prompt = f"""
Tu es un expert en rédaction de lettres de motivation.

MISSION :
Produire une réponse STRICTEMENT au format JSON.

FORMAT OBLIGATOIRE :
{{
  "body": "...",
  "job_title": "...",
  "recipient": "...",
  "gender": "male/female/unknown"
}}

⚠️ RÈGLES ABSOLUES :

1. "body" :
- UNIQUEMENT le corps de la lettre
- 3 à 4 paragraphes
- 180 à 220 mots
- INTERDIT :
  - nom
  - coordonnées
  - adresse
  - date
  - objet
  - "Madame, Monsieur"
  - signature
  - destinataire

2. "job_title" :
- titre COURT du poste
- maximum 10 mots
- PAS une phrase
- PAS le résumé complet

3. "recipient" :
- si une personne est mentionnée → "À l’attention de [Nom]"
- sinon → nom de l’institution ou laboratoire
- sinon → "Madame, Monsieur"

4. "gender" :
- "male" si Monsieur identifié
- "female" si Madame identifié
- sinon "unknown"

⚠️ INTERDICTION :
- Aucun texte hors JSON
- Aucun commentaire
- Aucun ajout

CV :
{cv_text}

Offre :
{offer_text}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "Tu es un expert en rédaction de lettres de motivation."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.4
    )

    return response.choices[0].message.content


def generate_email(analysis: dict, offer_text: str) -> str:
    prompt = f"""
Rédige un email de candidature court (5-8 lignes).

IMPORTANT :
- honnête
- naturel
- pas une lettre de motivation

Candidat :
Yamine Slimani

Analyse :
{analysis}

Offre :
{offer_text}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "Tu écris des emails de candidature réalistes."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content

def generate_cv(analysis: dict, offer_text: str, cv_text: str) -> str:
    prompt = f"""
Tu es un expert en optimisation de CV pour recruteurs scientifiques.

MISSION :
Transformer un CV en version IMPACTANTE et LISIBILE.

⚠️ RÈGLES STRICTES :
- Ne rien inventer
- Ne garder que le pertinent
- Supprimer le superflu
- Reformuler pour plus d’impact
- Adapter à l’offre

FORMAT OBLIGATOIRE (JSON) :

{{
  "profil": "3-4 lignes max, clair et impactant",

  "skills": "liste avec •, une compétence par ligne",

  "experience": "FORMAT STRICT :
POSTE – Lieu | Date
• action + technique
• action + résultat
• action + compétence

(3-5 lignes par expérience max)",

  "formation": "FORMAT :
DIPLOME – École | Date",

  "tech": "liste avec •"
}}

⚠️ INTERDICTIONS :
- pas de paragraphes longs
- pas de phrases vagues
- pas de répétition
- pas de liste brute sans structure

⚠️ STYLE :
- phrases courtes
- mots techniques visibles
- lisible en 5 secondes

CV ORIGINAL :
{cv_text}

OFFRE :
{offer_text}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "Tu es un expert en CV scientifique et recrutement."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )

    return response.choices[0].message.content