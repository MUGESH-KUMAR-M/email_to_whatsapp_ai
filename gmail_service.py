from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle
import os

# Gmail API read-only scope
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

def get_gmail_service():
    """
    Authenticates and returns an authorized Gmail API service instance.
    Works both locally and on Render by checking multiple credential paths.
    Handles token caching and refresh automatically.
    """
    creds = None

    # Common paths to look for credentials and token files
    base_dir = os.path.dirname(os.path.abspath(__file__))
    possible_cred_paths = [
        os.path.join(base_dir, "credentials.json"),
        "/opt/render/project/src/credentials.json",
        "/etc/secrets/credentials.json"
    ]
    possible_token_paths = [
        os.path.join(base_dir, "token.pkl"),
        "/opt/render/project/src/token.pkl",
        "/etc/secrets/token.pkl"
    ]

    # Resolve credentials.json path
    credentials_path = next((p for p in possible_cred_paths if os.path.exists(p)), None)
    if not credentials_path:
        raise FileNotFoundError(
            "[ERROR] credentials.json not found. Upload it as a Secret File on Render."
        )

    # Resolve token.pkl path
    token_path = next((p for p in possible_token_paths if os.path.exists(p)), os.path.join(base_dir, "token.pkl"))

    # Load existing credentials if available
    if os.path.exists(token_path):
        try:
            with open(token_path, "rb") as token:
                creds = pickle.load(token)
        except Exception as e:
            print(f"[WARN] Could not load token.pkl ({e}), starting new authentication.")

    # If no valid credentials, handle re-authentication
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("[INFO] Refreshing expired Gmail credentials...")
            creds.refresh(Request())
        else:
            print("[INFO] Starting new Gmail authentication flow...")
            if os.environ.get("RENDER"):
                raise RuntimeError(
                    "[ERROR] Cannot authenticate Gmail on Render — please run this locally once to generate token.pkl, "
                    "then upload it as a Secret File on Render."
                )
            flow = InstalledAppFlow.from_client_secrets_file(credentials_path, SCOPES)
            creds = flow.run_console()

        # Save new credentials for reuse
        with open(token_path, "wb") as token:
            pickle.dump(creds, token)
            print("[INFO] Gmail credentials saved to token.pkl")

    print("[INFO] Gmail authenticated successfully.")
    return build("gmail", "v1", credentials=creds)


def get_unread_important_emails(service):
    """
    Retrieves unread emails labeled 'Important' from the authenticated Gmail account.
    Returns a list of {subject, sender, snippet}.
    """
    print("[INFO] Checking for unread important emails...")
    try:
        results = service.users().messages().list(
            userId="me",
            labelIds=["UNREAD", "IMPORTANT"],
            maxResults=10
        ).execute()

        messages = results.get("messages", [])
        emails = []

        for msg in messages:
            msg_data = service.users().messages().get(userId="me", id=msg["id"]).execute()
            headers = msg_data.get("payload", {}).get("headers", [])
            subject = next((h["value"] for h in headers if h["name"] == "Subject"), "No subject")
            sender = next((h["value"] for h in headers if h["name"] == "From"), "Unknown sender")
            snippet = msg_data.get("snippet", "")
            emails.append({
                "subject": subject,
                "sender": sender,
                "snippet": snippet
            })

        print(f"[INFO] Retrieved {len(emails)} unread important emails.")
        return emails

    except Exception as e:
        print(f"[ERROR] Failed to fetch Gmail messages: {e}")
        return []
