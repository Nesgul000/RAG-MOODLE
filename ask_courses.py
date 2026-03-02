import chromadb
from sentence_transformers import SentenceTransformer
import requests
import json
import os

# Configuration
COLLECTION_NAME = "cours"
OLLAMA_URL = os.getenv('OLLAMA_URL', 'http://localhost:11434/api/generate')
MODEL_NAME = "deepseek-r1:latest"
TOP_K = 5

# Charger le modèle d'embedding (le même que pour la construction)
print("[INIT] Chargement du modèle d'embedding...")
embedder = SentenceTransformer('all-MiniLM-L6-v2')

# Connexion à ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_collection(name=COLLECTION_NAME)

print(f"[OK] Collection '{COLLECTION_NAME}' chargée")
print(f"[INFO] {collection.count()} chunks disponibles\n")


def search_relevant_chunks(question, top_k=5):
    """
    Recherche les chunks les plus pertinents pour une question.
    
    Returns:
        Liste de tuples (chunk_text, metadata, distance)
    """
    # Transformer la question en vecteur
    question_embedding = embedder.encode(question).tolist()
    
    # Rechercher dans la base
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=top_k,
        include=['documents', 'metadatas', 'distances']
    )
    
    # Formater les résultats
    chunks = []
    for i in range(len(results['documents'][0])):
        chunk = {
            'text': results['documents'][0][i],
            'metadata': results['metadatas'][0][i],
            'distance': results['distances'][0][i]
        }
        chunks.append(chunk)
    
    return chunks


def ask_with_rag(question):
    """
    Pose une question avec contexte RAG.
    """
    print(f"\n[QUESTION] {question}")
    print(f"[SEARCH] Recherche des passages pertinents...")
    
    # Trouver les chunks pertinents
    relevant_chunks = search_relevant_chunks(question, top_k=TOP_K)
    
    # Afficher les sources trouvées
    print(f"[SOURCES] {len(relevant_chunks)} passages trouvés :")
    for i, chunk in enumerate(relevant_chunks, 1):
        url = chunk['metadata'].get('page_url', 'N/A')
        distance = chunk['distance']
        print(f"  {i}. {url[:70]}... (score: {distance:.3f})")
    
    # Construire le contexte
    context_parts = []
    for i, chunk in enumerate(relevant_chunks, 1):
        context_parts.append(f"[PASSAGE {i}]\n{chunk['text']}")
    
    context = "\n\n---\n\n".join(context_parts)
    
    # Construire le prompt
    full_prompt = f"""Tu es un assistant qui aide un étudiant à comprendre ses cours.

Voici des extraits pertinents de ses cours :

{context}

---

Question de l'étudiant : {question}

Réponds de manière claire et pédagogique en te basant sur les passages ci-dessus. Si la réponse n'est pas dans les passages, dis-le clairement.

Réponse :"""
    
    # Envoyer à Ollama
    print(f"\n[OLLAMA] Génération de la réponse...")
    
    payload = {
        "model": MODEL_NAME,
        "prompt": full_prompt,
        "stream": False
    }
    
    try:
        response = requests.post(OLLAMA_URL, json=payload, timeout=120)
        
        if response.status_code == 200:
            result = response.json()
            answer = result.get('response', '[Erreur : pas de réponse]')
            return answer, relevant_chunks
        else:
            return f"[ERREUR] HTTP {response.status_code}", []
    
    except requests.exceptions.ConnectionError:
        return "[ERREUR] Impossible de se connecter à Ollama. Est-il démarré ? (ollama serve)", []
    except Exception as e:
        return f"[ERREUR] {str(e)}", []


def main():
    """
    Mode interactif de questions/réponses.
    """
    print("="*70)
    print("       SYSTÈME RAG - Questions sur tes cours Moodle")
    print("="*70)
    print("\nCommandes :")
    print("  - Tape ta question pour obtenir une réponse")
    print("  - 'sources' : afficher les sources du dernier résultat")
    print("  - 'quit' ou 'exit' : quitter")
    print("\n" + "="*70 + "\n")
    
    last_sources = []
    
    while True:
        # Demander une question
        user_input = input("📚 Votre question : ")
        
        # Commandes spéciales
        if user_input.lower() in ['quit', 'exit', 'quitter']:
            print("\n[BYE] Au revoir ! Bon courage pour tes études ! 🎓")
            break
        
        if user_input.lower() == 'sources':
            if last_sources:
                print("\n[SOURCES] Dernières sources utilisées :")
                for i, chunk in enumerate(last_sources, 1):
                    url = chunk['metadata'].get('page_url', 'N/A')
                    print(f"\n{i}. {url}")
                    print(f"   Extrait : {chunk['text'][:200]}...")
            else:
                print("[INFO] Aucune question posée encore")
            continue
        
        if not user_input.strip():
            print("[ERREUR] Question vide")
            continue
        
        # Obtenir la réponse
        answer, sources = ask_with_rag(user_input)
        last_sources = sources
        
        # Afficher la réponse
        print("\n" + "="*70)
        print("📖 RÉPONSE :")
        print("="*70)
        print(answer)
        print("="*70 + "\n")


if __name__ == '__main__':
    main()