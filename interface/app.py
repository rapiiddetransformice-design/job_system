import streamlit as st
import json
import os
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from job_core.pipeline import process_offer

st.title("Analyseur d'offres d'emploi")
offer_text = st.text_area("Colle ton offre ici :", height=300)

if st.button("Analyser"):
    if offer_text.strip() == "":
        st.warning("Veuillez coller une offre.")
    else:
        result = process_offer(offer_text)

        st.subheader("Résumé")
        st.write(result["analysis"]["summary"])

        st.subheader("Score de compatibilité")
        st.write(f"{result['analysis']['match_score']} / 100")
        st.write(result["analysis"]["match_reason"])

        if result["analysis"]["match_score"] < 50:
            st.warning("⚠️ Offre peu pertinente")

        st.subheader("Hard skills")
        st.write(result["analysis"]["skills"])

        st.subheader("Soft skills")
        st.write(result["analysis"]["soft_skills"])

        st.subheader("Mode de candidature")
        st.write(result["analysis"]["application_mode"])

        st.subheader("📄 Aperçu lettre")
        st.write(result["letter_json"])

        st.subheader("Email de candidature")
        st.text_area("Email", result["email"], height=200)

        st.subheader("Dossier créé")
        st.write(result["folder"])

if st.button("Voir candidatures"):
    if os.path.exists("data/applications.json"):
        with open("data/applications.json", "r") as f:
            data = json.load(f)
        st.write(data)
    else:
        st.warning("Aucune candidature enregistrée.")





















