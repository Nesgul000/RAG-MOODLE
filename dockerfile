# Image de base Python
FROM python:3.11-slim

# Variables d'environnement
ENV PYTHONUNBUFFERED=1
ENV DEBIAN_FRONTEND=noninteractive

# Installer les dépendances système
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Créer le répertoire de travail
WORKDIR /app

# Copier les fichiers de requirements
COPY requirements.txt .

# Installer les dépendances Python
RUN pip install --no-cache-dir -r requirements.txt

# Pré-télécharger le modèle d'embedding (pour gagner du temps)
RUN python -c "from sentence_transformers import SentenceTransformer; SentenceTransformer('all-MiniLM-L6-v2')"

# Copier tous les fichiers du projet
COPY . .

# Créer les dossiers nécessaires
RUN mkdir -p chroma_db

# Exposer un port (si tu veux ajouter une interface web plus tard)
EXPOSE 8000

# Commande par défaut
CMD ["python", "ask_courses.py"]