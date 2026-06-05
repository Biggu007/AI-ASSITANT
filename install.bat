@echo off
echo ======================================
echo JARVIS AI Assistant - Installation
echo ======================================
echo.

echo Installing Python dependencies...
pip install -r requirements.txt

echo.
echo ======================================
echo Installation Complete!
echo ======================================
echo.
echo Next steps:
echo 1. Get API key from https://console.groq.com/keys (free)
echo 2. Copy .env.example to .env
echo 3. Add your API key to .env
echo 4. Run: python main.py
echo.
pause
