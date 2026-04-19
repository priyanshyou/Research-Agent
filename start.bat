@echo off
echo ==============================================
echo Deep Research Agent API
echo ==============================================

cd backend
echo Starting FastAPI server...
:: Wait for 2 seconds to make it look smooth
timeout /t 2 /nobreak > NUL

:: Open browser immediately before starting uvicorn, giving server time to start
start http://localhost:8000

:: Run the server
.\venv\Scripts\python -m uvicorn main:app --reload --port 8000

pause
