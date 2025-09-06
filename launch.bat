@echo off
echo Starting Persona Dev Assistant Dashboard...

call venv\Scripts\activate

if not exist "app.py" (
    echo Error: app.py not found
    pause
    exit /b 1
)

echo Starting Streamlit...
venv\Scripts\python -m streamlit run app.py

pause
