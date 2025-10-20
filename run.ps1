# PowerShell script to run Dental Caries Detection System

Write-Host "Starting Dental Caries Detection System..." -ForegroundColor Green
Write-Host "Installing requirements..." -ForegroundColor Yellow

pip install -r requirements.txt

Write-Host "Starting Flask application..." -ForegroundColor Green
python app.py
