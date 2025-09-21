# Tailwind CSS Development Server Startup Script
# This script automatically activates venv and starts Tailwind watcher

Write-Host "🎨 Starting Tailwind CSS Development Server..." -ForegroundColor Green

# Set location to project directory
Set-Location "C:\Users\alisa\OneDrive\Desktop\django with chaio="

# Check if virtual environment exists
if (Test-Path ".\.venv\Scripts\Activate.ps1") {
    Write-Host "✅ Activating virtual environment..." -ForegroundColor Yellow
    & .\.venv\Scripts\Activate.ps1
    
    Write-Host "✅ Virtual environment activated!" -ForegroundColor Green
    
    # Navigate to Django project
    Set-Location "chaiaurdjango"
    
    Write-Host "🎨 Starting Tailwind CSS watcher..." -ForegroundColor Yellow
    Write-Host "👀 Tailwind is now watching for changes..." -ForegroundColor Cyan
    Write-Host "⚡ Press Ctrl+C to stop the watcher" -ForegroundColor Yellow
    Write-Host ""
    
    # Start Tailwind development server
    python manage.py tailwind start
    
} else {
    Write-Host "❌ Virtual environment not found!" -ForegroundColor Red
    Write-Host "Please ensure .venv folder exists in the project directory" -ForegroundColor Red
}