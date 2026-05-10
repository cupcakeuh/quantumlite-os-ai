@echo off
echo Starting FuzzyQ Core Platform...

echo 1. Starting Backend...
start cmd /k "cd backend && pip install -r requirements.txt && python run.py"

echo 2. Starting Frontend...
start cmd /k "cd frontend && npm install && npm run dev"

echo All services initiated.
