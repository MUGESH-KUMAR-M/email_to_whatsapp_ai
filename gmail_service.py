from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
import pickle
import os

# Read-only access to Gmail messages
SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]

def get_gmail_service():
    """
    Authenticates the user and returns an authorized Gmail API service instance.
    Handles token caching and automatic refresh.
    """
    creds = None
    token_path = "token.pkl"

    # Load existing credentials if available
    if os.path.exists(token_path):
        with open(token_path, "rb") as token:
            creds = pickle.load(token)

    # If no valid credentials, start a new OAuth flow
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("[INFO] Refreshing expired Gmail credentials...")
            creds.refresh(Request())
        else:
            print("[INFO] Starting new Gmail authentication flow...")
            flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
            creds = flow.run_console()  # Use terminal-based auth for reliability
        # Save new credentials for future use
        with open(token_path, "wb") as token:
            pickle.dump(creds, token)
            print("[INFO] Gmail credentials saved to token.pkl")

    # Build and return Gmail service client
    return build("gmail", "v1", credentials=creds)

def get_unread_important_emails(service):
    """
    Retrieves unread emails labeled 'Important' from the authenticated Gmail account.
    Returns a list of dictionaries with subject, sender, and snippet.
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
