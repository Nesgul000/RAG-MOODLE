@echo off
echo 🐋 Setup Docker pour RAG Courses
echo ================================

REM Vérifier Docker
docker --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Docker n'est pas installé
    exit /b 1
)

echo ✅ Docker détecté

REM Construire les images
echo 📦 Construction des images...
docker-compose build

REM Démarrer Ollama
echo 🚀 Démarrage d'Ollama...
docker-compose up -d ollama

REM Attendre
echo ⏳ Attente (30s)...
timeout /t 30 /nobreak >nul

REM Télécharger le modèle
echo 📥 Téléchargement de DeepSeek-R1...
docker exec ollama-server ollama pull deepseek-r1:latest

echo.
echo ✅ Installation terminée !
echo.
echo Pour scraper : docker-compose run --rm rag-app python scrape.py
echo Pour construire la base : docker-compose run --rm rag-app python build_course_db.py
echo Pour poser des questions : docker-compose run --rm rag-app python ask_courses.py