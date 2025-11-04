import os
import time
import google.generativeai as genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure Gemini API
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Always important SKCT email senders
IMPORTANT_SENDERS = [
    "ptdivision@skct.edu.in",
    "aidspc@skct.edu.in",
    "office@skct.edu.in",
    "principal@skct.edu.in",
    "transport@skct.edu.in",
    "internalexams@skct.edu.in",
    "maheswaran.cp@skct.edu.in"
]

def is_email_important(subject, snippet, sender):
    """
    Determines whether an email is important enough to trigger a WhatsApp alert.
    Uses Gemini 2.5 Flash for reasoning, with a manual whitelist for SKCT senders.
    """

    sender_lower = sender.lower().strip()

    # Step 1: Auto-detect VIP senders
    if any(email in sender_lower for email in IMPORTANT_SENDERS):
        print(f"[INFO] VIP sender detected: {sender}")
        return True

    # Step 2: Use Gemini AI for content-based classification
    prompt = f"""
    You are an AI email filter. 
    Determine if the following email is important enough to notify the user.

    From: {sender}
    Subject: {subject}
    Body: {snippet}

    Reply only with "yes" if this email is important 
    (related to academics, official notices, management, exams, or deadlines).
    Otherwise reply "no".
    """

    for attempt in range(2):  # retry once if Gemini fails
        try:
            model = genai.GenerativeModel("gemini-2.0-flash-exp")  # Gemini 2.5 Flash
            response = model.generate_content(prompt)

            if not hasattr(response, "text") or not response.text:
                print("[WARN] Empty response from Gemini.")
                continue

            answer = response.text.strip().lower()
            print(f"[AI] Gemini 2.5 Flash response: {answer}")
            return "yes" in answer

        except Exception as e:
            print(f"[ERROR] Gemini 2.5 Flash failed (attempt {attempt+1}): {e}")
            time.sleep(2)

    # Step 3: Fallback to gemini-pro if repeated failure
    try:
        print("[INFO] Falling back to gemini-pro model...")
        fallback_model = genai.GenerativeModel("gemini-pro")
        response = fallback_model.generate_content(prompt)
        answer = response.text.strip().lower()
        print(f"[AI] Gemini-Pro response: {answer}")
        return "yes" in answer
    except Exception as final_error:
        print(f"[CRITICAL] All AI attempts failed: {final_error}")
        return False
