import streamlit as st
import json
import os
import sys

# 🔥 permet à Streamlit de trouver les modules
sys.path.append(os.path.abspath("."))

from job_core.pipeline import process_offer

# 🎯 UI
st.set_page_config(page_title="Analyseur d'offres", layout="centered")

st.title("🔍 Analyseur d'offres d'emploi")

# 📥 Input
offer_text = st.text_area("Colle ton offre ici :", height=300)

# 🚀 Analyse
if st.button("Analyser"):
    if offer_text.strip() == "":
        st.warning("Veuillez coller une offre.")
    else:
        try:
            result = process_offer(offer_text)

            # 🧠 Résumé
            st.subheader("📌 Résumé")
            st.write(result["analysis"].get("summary", ""))

            # 🎯 Score
            st.subheader("🎯 Score de compatibilité")
            score = result["analysis"].get("match_score", 0)
            st.write(f"{score} / 100")
            st.write(result["analysis"].get("match_reason", ""))

            if score < 50:
                st.warning("⚠️ Offre peu pertinente")

            # 🧪 Hard skills
            st.subheader("🧪 Hard skills")
            st.write(result["analysis"].get("skills", []))

            # 🧠 Soft skills
            st.subheader("🧠 Soft skills")
            st.write(result["analysis"].get("soft_skills", []))

            # 📬 Mode candidature
            st.subheader("📬 Mode de candidature")
            st.write(result["analysis"].get("application_mode", ""))

            # 📄 Lettre (aperçu)
            st.subheader("📄 Aperçu lettre")
            if "letter" in result:
                st.write(result["letter"])
            elif "letter_json" in result:
                st.write(result["letter_json"])
            else:
                st.info("Lettre non disponible")

            # 📧 Email
            st.subheader("📧 Email de candidature")
            if "email" in result:
                st.text_area("Email", result["email"], height=200)
            else:
                st.info("Email non disponible")

            # 📁 Dossier
            st.subheader("📁 Dossier créé")
            st.write(result.get("folder", "Non disponible"))

        except Exception as e:
            st.error("❌ Erreur lors de l'analyse")
            st.text(str(e))


# 📂 Historique
if st.button("Voir candidatures"):
    try:
        if os.path.exists("data/applications.json"):
            with open("data/applications.json", "r") as f:
                data = json.load(f)
            st.write(data)
        else:
            st.warning("Aucune candidature enregistrée.")
    except Exception as e:
        st.error("Erreur lecture fichier")
        st.text(str(e))
    
