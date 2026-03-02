#!/bin/bash

echo "🐋 Setup Docker pour RAG Courses"
echo "================================"

# Vérifier que Docker est installé
if ! command -v docker &> /dev/null; then
    echo "❌ Docker n'est pas installé. Installe-le depuis https://docker.com"
    exit 1
fi

echo "✅ Docker détecté"

# Construire les images
echo "📦 Construction des images Docker..."
docker-compose build

# Démarrer Ollama
echo "🚀 Démarrage d'Ollama..."
docker-compose up -d ollama

# Attendre qu'Ollama soit prêt
echo "⏳ Attente du démarrage d'Ollama (30s)..."
sleep 30

# Télécharger le modèle DeepSeek
echo "📥 Téléchargement de DeepSeek-R1 (cela peut prendre 5-10 min)..."
docker exec ollama-server ollama pull deepseek-r1:latest

echo ""
echo "✅ Installation terminée !"
echo ""
echo "Pour scraper tes cours Moodle :"
echo "  1. Modifie scrape.py avec tes identifiants"
echo "  2. Lance : docker-compose run --rm rag-app python scrape.py"
echo ""
echo "Pour construire la base vectorielle :"
echo "  docker-compose run --rm rag-app python build_course_db.py"
echo ""
echo "Pour poser des questions :"
echo "  docker-compose run --rm rag-app python ask_courses.py"
echo ""