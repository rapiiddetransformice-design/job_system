@echo off
cd /d %~dp0
python -m streamlit run interface/app.py
pause