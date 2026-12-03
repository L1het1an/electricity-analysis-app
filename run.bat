@echo off
REM Start the Household Electricity Consumption Analysis app on port 8501.
REM Double-click this file, then open http://localhost:8501 in your browser.

cd /d "%~dp0"

echo ============================================
echo   Household Electricity Consumption Analysis
echo ============================================
echo.
echo   URL : http://localhost:8501
echo   Stop: press Ctrl+C in this window
echo.

if not exist "data\processed\measurements.csv" (
    echo [!] data\processed\measurements.csv is missing.
    echo     Run the ingestion step first:
    echo       python -c "from pathlib import Path; from src.data.repository import CSVDataRepository; CSVDataRepository(Path('data/processed')).ingest_raw_csv(Path('data/raw/household_electricity_consumption.csv'))"
    echo.
    pause
    exit /b 1
)

"E:\python\python.exe" -m streamlit run app.py --server.port 8501

pause
