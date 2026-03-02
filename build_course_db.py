import chromadb
from sentence_transformers import SentenceTransformer
import re

# Configuration
CONTENT_FILE = "moodle_courses.txt"
COLLECTION_NAME = "mes_cours"
CHUNK_SIZE = 500  # Nombre de mots par chunk

# Modèle d'embedding (local, gratuit, performant)
print("[INIT] Chargement du modèle d'embedding...")
embedder = SentenceTransformer('all-MiniLM-L6-v2')
print("[OK] Modèle chargé")

# Base de données ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")


def chunk_text(text, chunk_size=500, overlap=50):
    """
    Découpe le texte en morceaux avec chevauchement.
    
    Args:
        text: Le texte à découper
        chunk_size: Taille en mots de chaque chunk
        overlap: Nombre de mots qui se chevauchent entre chunks
    
    Returns:
        Liste de chunks
    """
    # Séparer en mots
    words = text.split()
    chunks = []
    
    for i in range(0, len(words), chunk_size - overlap):
        chunk = ' '.join(words[i:i + chunk_size])
        if len(chunk.strip()) > 100:  # Ignorer les chunks trop petits
            chunks.append(chunk)
    
    return chunks


def extract_pages(content):
    """
    Sépare le contenu par page (basé sur les marqueurs --- PAGE: ---).
    
    Returns:
        Liste de tuples (url, contenu)
    """
    pages = []
    
    # Séparer par le marqueur de page
    parts = content.split('--- PAGE:')
    
    for part in parts[1:]:  # Ignorer la première partie vide
        lines = part.strip().split('\n', 1)
        if len(lines) == 2:
            url = lines[0].strip().replace('---', '').strip()
            page_content = lines[1].strip()
            pages.append((url, page_content))
    
    return pages


def build_database():
    """
    Construit la base de données vectorielle à partir du fichier texte.
    """
    # Charger le contenu
    print(f"[LOAD] Chargement de {CONTENT_FILE}...")
    with open(CONTENT_FILE, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print(f"[OK] {len(content)} caractères chargés")
    
    # Extraire les pages
    pages = extract_pages(content)
    print(f"[PAGES] {len(pages)} pages trouvées")
    
    # Créer ou recréer la collection
    try:
        client.delete_collection(COLLECTION_NAME)
        print(f"[DB] Collection existante supprimée")
    except:
        pass
    
    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"description": "Cours Moodle"}
    )
    print(f"[DB] Collection '{COLLECTION_NAME}' créée")
    
    # Traiter chaque page
    total_chunks = 0
    
    for page_idx, (url, page_content) in enumerate(pages):
        print(f"\n[PAGE {page_idx + 1}/{len(pages)}] {url[:60]}...")
        
        # Découper en chunks
        chunks = chunk_text(page_content, chunk_size=CHUNK_SIZE, overlap=50)
        print(f"  → {len(chunks)} chunks créés")
        
        # Créer les embeddings et stocker
        for chunk_idx, chunk in enumerate(chunks):
            # Créer l'embedding
            embedding = embedder.encode(chunk).tolist()
            
            # ID unique
            chunk_id = f"page{page_idx}_chunk{chunk_idx}"
            
            # Métadonnées
            metadata = {
                "page_url": url,
                "page_index": page_idx,
                "chunk_index": chunk_idx,
            }
            
            # Ajouter à la collection
            collection.add(
                embeddings=[embedding],
                documents=[chunk],
                metadatas=[metadata],
                ids=[chunk_id]
            )
            
            total_chunks += 1
        
        print(f"  ✓ {len(chunks)} chunks ajoutés à la base")
    
    print(f"\n{'='*60}")
    print(f"[SUCCESS] Base de données créée avec succès !")
    print(f"  - {len(pages)} pages")
    print(f"  - {total_chunks} chunks")
    print(f"  - Stockée dans : ./chroma_db/")
    print(f"{'='*60}")


if __name__ == '__main__':
    build_database()