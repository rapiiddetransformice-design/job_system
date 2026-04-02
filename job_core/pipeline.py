from job_modules.parser import clean
from job_modules.analyzer import analyze
from job_modules.generator import generate_letter, generate_email, generate_cv
from job_modules.cv_loader import load_cv

from data.file_manager import (
    fill_template,
    create_application_folder,
    save_json,
    save_txt,
    save_docx
)

import json


# 🔥 nettoyage texte
def clean_text(text):
    return text.replace("\n\n", "\n").strip()


def process_offer(text: str):
    cleaned = clean(text)
    analysis = analyze(cleaned)

    # 🔥 LETTRE (JSON)
    letter_json = generate_letter(analysis, text)
    letter_data = json.loads(letter_json)

    body = letter_data["body"]
    job_title = letter_data["job_title"]
    recipient = letter_data["recipient"]
    gender = letter_data["gender"]

    # 🔥 EMAIL
    email = generate_email(analysis, text)

    # 🔥 CV
    cv_text = load_cv()
    cv_json = generate_cv(analysis, text, cv_text)
    cv_data = json.loads(cv_json)

    profil = clean_text(cv_data["profil"])
    skills = clean_text(cv_data["skills"])
    experience = clean_text(cv_data["experience"])
    formation = clean_text(cv_data["formation"])
    tech = clean_text(cv_data["tech"])

    # 🔥 forcer bullet points si IA se trompe
    if "•" not in skills:
        skills = "\n".join([f"• {s.strip()}" for s in skills.split(",") if s.strip()])

    if "•" not in tech:
        tech = "\n".join([f"• {s.strip()}" for s in tech.split(",") if s.strip()])

    # 📁 DOSSIER
    title = job_title if job_title else "offer"
    folder_path = create_application_folder(title)

    # 📊 JSON analyse
    save_json(folder_path, "analysis.json", analysis)

    # 📄 résumé lisible
    summary_text = f"""
Résumé : {analysis['summary']}

Score : {analysis['match_score']} / 100
"""
    save_txt(folder_path, "resume.txt", summary_text)

    # 🧠 salutation intelligente
    if gender == "female":
        salutation = "Madame"
    elif gender == "male":
        salutation = "Monsieur"
    else:
        salutation = "Madame, Monsieur"

    # 📄 LETTRE WORD (template)
    fill_template(
        "templates/lettre_template.docx",
        f"{folder_path}/lettre_motivation.docx",
        {
            "[POSTE]": job_title,
            "[DESTINATAIRE]": recipient,
            "[SALUTATION]": salutation,
            "[CONTENU]": body
        }
    )

    # 📄 CV WORD (template)
    fill_template(
        "templates/cv_template.docx",
        f"{folder_path}/cv_adapte.docx",
        {
            "[PROFIL]": profil,
            "[SKILLS]": skills,
            "[EXPERIENCE]": experience,
            "[FORMATION]": formation,
            "[TECH]": tech
        }
    )

    # 📄 EMAIL WORD
    save_docx(folder_path, "email.docx", email)

    return {
        "analysis": analysis,
        "folder": folder_path
    }