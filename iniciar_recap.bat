@echo off

echo Iniciando API RECAP...

cd C:\Users\jessi\rag_recap
start cmd /k python -m uvicorn api_recap:app --reload

timeout /t 5

echo Iniciando NGROK...

start cmd /k ngrok http 8000

echo Sistema RECAP iniciado
pause
