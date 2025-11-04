from gmail_service import get_gmail_service, get_unread_important_emails
from whatsapp_service import send_whatsapp_message
from ai_filter import is_email_important
import time

def run_forever():
    """
    Continuously monitors Gmail for new important unread emails.
    If any are found, they are immediately processed and sent via WhatsApp.
    """
    print("[STARTUP] Email-to-WhatsApp AI notifier running in real-time mode.")

    processed_message_ids = set()
    service = get_gmail_service()

    while True:
        try:
            emails = get_unread_important_emails(service)

            for email in emails:
                # Create a unique key per message (subject + sender + snippet)
                email_key = f"{email['subject']}-{email['sender']}"
                if email_key in processed_message_ids:
                    continue  # Skip duplicates already processed

                subject = email["subject"]
                sender = email["sender"]
                snippet = email["snippet"]

                if is_email_important(subject, snippet, sender):
                    message = (
                        f"Important Email Alert\n"
                        f"From: {sender}\n"
                        f"Subject: {subject}\n\n"
                        f"{snippet}"
                    )
                    send_whatsapp_message(message)
                    print(f"[ALERT] Sent WhatsApp notification for: {subject}")
                else:
                    print(f"[SKIP] Not important: {subject} ({sender})")

                processed_message_ids.add(email_key)

            # Sleep 15 seconds between checks for near real-time detection
            time.sleep(15)

        except Exception as e:
            print(f"[ERROR] {e}")
            print("[RETRY] Waiting 60 seconds before retry...\n")
            time.sleep(60)

if __name__ == "__main__":
    run_forever()
