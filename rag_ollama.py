import requests
import json

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "deepseek-r1:latest"

CONTEXT_FILE = "documents_content.txt"

def load_context():

    try:
        with open(CONTEXT_FILE, 'r', encoding='utf-8') as f:
            content = f.read()
        
        print(f"[CONTEXTE] {len(content)} caracteres charges depuis {CONTEXT_FILE}")
        return content
    
    except FileNotFoundError:
        print(f"Fichier {CONTEXT_FILE} introuvable.")
        print("Veuillez d'abord executer get_docs_content.py")
        return None

def ask_ollama(prompt, context):

    full_prompt = f"""Tu es un assistant qui répond aux questions en te basant UNIQUEMENT sur le contexte fourni ci-dessous.

CONTEXTE :
{context}

---

QUESTION : {prompt}

RÉPONSE (base-toi uniquement sur le contexte ci-dessus) :"""
    
    payload = {
        "model": MODEL_NAME,
        "prompt": full_prompt,
        "stream": False
    }
    
    try:
        print("\n Envoi de la requete...")
        response = requests.post(OLLAMA_URL, json=payload)
        
        if response.status_code == 200:
            result = response.json()
            return result.get('response', 'Pas de reponse')
        else:
            return f"[ERREUR] Code HTTP {response.status_code}"
    
    except Exception as e:
        return f"[ERREUR] {str(e)}"
    
def main():

    print("="*60)
    print("       RAG avec Ollama + DeepSeek-R1")
    print("="*60)
    
    context = load_context()
    
    if not context:
        print("\n[STOP] Impossible de continuer sans contexte.")
        return
    
    print("\n[INFO] Tapez 'quit' ou 'exit' pour quitter\n")

    while True:
        user_question = input("\nVotre question : ")

        if user_question.lower() in ['quit', 'exit', 'quitter']:
            print("\n[BYE] Au revoir !")
            break

        if not user_question.strip():
            print("[ERREUR] Question vide, reessayez.")
            continue

        answer = ask_ollama(user_question, context)
        
        print("\n" + "="*60)
        print("REPONSE :")
        print("="*60)
        print(answer)
        print("="*60)


if __name__ == '__main__':
    main()