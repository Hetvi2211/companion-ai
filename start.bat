@echo off
echo Starting CompanionAI...
echo.

echo [1/2] Starting backend API server...
start "CompanionAI Backend" cmd /k "python main.py"

echo [2/2] Waiting 3 seconds, then starting frontend...
timeout /t 3 /nobreak > nul

start "CompanionAI Frontend" cmd /k "streamlit run src/frontend/app.py --server.port 8501"

echo.
echo ✅ CompanionAI is starting up!
echo.
echo 📡 Backend API: http://localhost:8002
echo 🌐 Frontend App: http://localhost:8501
echo 📚 API Documentation: http://localhost:8002/docs
echo.
pause