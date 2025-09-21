# Django + Tailwind Development Server Startup Script
# This script automatically activates venv and starts both servers

Write-Host "🚀 Starting Django + Tailwind Development Environment..." -ForegroundColor Green

# Set location to project directory
Set-Location "C:\Users\alisa\OneDrive\Desktop\django with chaio="

# Check if virtual environment exists
if (Test-Path ".\.venv\Scripts\Activate.ps1") {
    Write-Host "✅ Activating virtual environment..." -ForegroundColor Yellow
    & .\.venv\Scripts\Activate.ps1
    
    Write-Host "✅ Virtual environment activated!" -ForegroundColor Green
    
    # Navigate to Django project
    Set-Location "chaiaurdjango"
    
    Write-Host "🌐 Starting Django development server..." -ForegroundColor Yellow
    Write-Host "📱 Django will run on: http://127.0.0.1:8000/" -ForegroundColor Cyan
    Write-Host "🎨 Open another terminal and run 'python manage.py tailwind start' for Tailwind CSS" -ForegroundColor Cyan
    Write-Host "⚡ Press Ctrl+C to stop the server" -ForegroundColor Yellow
    Write-Host ""
    
    # Start Django server
    python manage.py runserver
    
} else {
    Write-Host "❌ Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please ensure .venv folder exists in the project directory" -ForegroundColor Red
}