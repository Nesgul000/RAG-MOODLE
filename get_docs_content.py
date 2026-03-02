from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
import os.path

SCOPES = ['https://www.googleapis.com/auth/documents.readonly']

DOCUMENT_IDS = [
    '1uuR3mXwzTKM9Bj1D9uLWsD4JrTuEMVO05PzcR0Bazvw',
    '1jKtqA-sV3UPneYi9iUsRM05ecQF4Ly_CcakdvcC6UU0',
    '1CeaTel4EcJ8IoWVdE3RqFstakHHXNk0eBrDlhwoYFCA',
    '1wLCj8IeMRzZhb9db1klvD1Y3hMKa_Pb4f2siD83GnKc',
    '10U2ysQV-xlzzgepW_cdnr7_gBilM7BkXSOt3y_ruD_s',
    '1g9fUjQIJc_yyc3YNNZfy5e-wK1vr4rSGZSy6rqUOz8Y',
]

def authenticate():

    creds = None
   
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
   
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)

        with open('token.json', 'w') as token:
            token.write(creds.to_json())
   
    return creds

def get_document_content(service, document_id):
    try:
        document = service.documents().get(documentId=document_id).execute()
        
        content = []
        for element in document.get('body').get('content'):
            if 'paragraph' in element:
                for text_run in element.get('paragraph').get('elements'):
                    if 'textRun' in text_run:
                        content.append(text_run.get('textRun').get('content'))
        
        return ''.join(content)
    
    except Exception as e:
        print(f"Erreur lors de la récupération du document {document_id}: {e}")
        return None


def main():
    print("Authentification en cours...")
    creds = authenticate()
    
    service = build('docs', 'v1', credentials=creds)
    
    print(f"\nRécupération de {len(DOCUMENT_IDS)} document(s)...\n")
    
    all_content = []
    for doc_id in DOCUMENT_IDS:
        print(f"Lecture du document : {doc_id}")
        content = get_document_content(service, doc_id)
        
        if content:
            all_content.append(content)
            print(f"Récupéré : {len(content)} caractères\n")
        else:
            print(f"Échec de récupération\n")
    
    if all_content:
        combined = "NOUVEAU DOCUMENT".join(all_content)
        print(f"Total récupéré : {len(combined)} caractères")
        print(f"\nAperçu des 500 premiers caractères :\n")
        print(combined[:500])
        print("...")
        
        with open('documents_content.txt', 'w', encoding='utf-8') as f:
            f.write(combined)
        print(f"\nContenu sauvegardé dans 'documents_content.txt'")


if __name__ == '__main__':
    main()