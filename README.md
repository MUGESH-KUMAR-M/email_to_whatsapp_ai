Perfect 🔥 — here’s your **complete, professional `README.md`** for the `email_to_whatsapp_ai` project.
It explains setup, environment, deployment (Render/Replit), and usage clearly — like a real open-source production-grade project.

---

### **`README.md`**

```markdown
# 📧 Email to WhatsApp AI Notifier

A lightweight, AI-powered Python automation that monitors your Gmail inbox and sends WhatsApp alerts **only for important emails**.

This system uses:
- **Gmail API** for email access  
- **Gemini 2.5 Flash** for AI-based importance detection  
- **Twilio WhatsApp API** for message delivery  
- **Python + dotenv** for clean, environment-based configuration  

---

## 🚀 Features

- Fetches **unread + important** Gmail emails automatically  
- Recognizes **key SKCT department senders** instantly  
- Uses **Gemini 2.5 Flash AI** to decide if other emails matter  
- Sends **WhatsApp notifications** for critical messages  
- Runs **24 / 7**, restarts automatically on error  
- Fully configurable and deployable **for free**

---

## 📁 Project Structure

```

email_to_whatsapp_ai/
│
├── main.py                   # Main loop: fetches, filters, and sends messages
├── gmail_service.py           # Gmail API authentication + message fetch
├── ai_filter.py               # Gemini 2.5 Flash AI logic + SKCT whitelist
├── whatsapp_service.py        # Twilio WhatsApp message sender
├── requirements.txt           # Python dependencies
├── credentials.json           # Gmail OAuth client file
├── .env                       # Environment variables (never commit)
└── README.md                  # Documentation

```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone or Download
```bash
git clone https://github.com/yourusername/email_to_whatsapp_ai.git
cd email_to_whatsapp_ai
````

### 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 3️⃣ Create a `.env` File

Add your keys and credentials:

```
GEMINI_API_KEY=your_gemini_api_key
TWILIO_ACCOUNT_SID=ACxxxxxxxxxxxxxxxxxxxxxx
TWILIO_AUTH_TOKEN=xxxxxxxxxxxxxxxxxxxxxx
TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886
MY_WHATSAPP_NUMBER=whatsapp:+91XXXXXXXXXX
```

### 4️⃣ Add Gmail OAuth Credentials

Place your downloaded `credentials.json` (from Google Cloud Console) in the project root.

> **Note:** The Gmail account you log in with during authentication is the only inbox that will be monitored.

---

## 💬 Usage

Start the bot locally:

```bash
python main.py
```

On first run, it will open a browser (or console link) to sign in with your Gmail account.
Once authorized, it saves `token.pkl` for future use.

Every time a new **important email** arrives, it’s analyzed by Gemini and, if relevant, sent to your WhatsApp instantly.

---

## 🧠 AI Filtering Logic

1. **Whitelist Check:**
   Auto-marks these SKCT senders as important:

   ```
   ptdivision@skct.edu.in
   aidspc@skct.edu.in
   office@skct.edu.in
   principal@skct.edu.in
   transport@skct.edu.in
   internalexams@skct.edu.in
   maheswaran.cp@skct.edu.in
   ```

2. **Gemini AI Analysis:**
   Other senders are evaluated using **Gemini 2.5 Flash** with the prompt:

   > “Is this email important enough to notify via WhatsApp?”

3. **Decision:**

   * “yes” → Sent via Twilio WhatsApp
   * “no” → Ignored

---

## 🌐 Free Deployment Options

### **Option 1 — Render.com (Recommended)**

1. Push your code to GitHub.
2. Create a free Render account → New → **Web Service**
3. Connect repo → Build command:

   ```
   pip install -r requirements.txt
   ```

   Start command:

   ```
   python main.py
   ```
4. Add `.env` variables on Render dashboard.
5. Use [UptimeRobot](https://uptimerobot.com) to ping your Render URL every 5 min to keep it always alive.

### **Option 2 — Replit**

1. Upload files to [Replit.com](https://replit.com)
2. Add `.env` secrets.
3. Click “Run”.
4. Enable “Always On” for continuous operation.

---

## 🧰 Requirements

| Dependency                 | Purpose                         |
| -------------------------- | ------------------------------- |
| `google-api-python-client` | Gmail API access                |
| `google-auth-oauthlib`     | OAuth2 authentication           |
| `google-generativeai`      | Gemini 2.5 Flash AI             |
| `twilio`                   | WhatsApp message sending        |
| `python-dotenv`            | Environment variable management |

---

## 🧩 Logging Style

The console logs all activity in clean, production format:

```
[STARTUP] Email-to-WhatsApp AI notifier initialized.
[INFO] Found 3 unread important emails.
[AI] Gemini 2.5 Flash response: yes
[ALERT] WhatsApp notification sent for: Internal Exam Schedule
[CYCLE] Completed. Sleeping for 15 seconds.
```

---

## ⚠️ Notes

* This bot only monitors the Gmail account used during login.
* To switch accounts: delete `token.pkl` and re-run `main.py`.
* Don’t commit `.env` or `credentials.json` to GitHub (security risk).
* Gmail’s free API limits apply — stay under 250 queries/day for free use.

---

## 💡 Future Upgrades

* Gmail Push Notifications (webhook-based real-time alerts)
* Telegram / Discord integrations
* Voice or SMS summaries
* Multi-account monitoring

---

## 🧑‍💻 Author

**Mugesh Kumar (MK)**
📧 `mugeshkumar971@gmail.com`
⚙️ Dept. of Artificial Intelligence and Data Science, SKCT

---

## 🪪 License

This project is released under the **MIT License**.
You can freely use, modify, and deploy it for personal or educational projects.

```

---

Would you like me to generate a **ready-to-upload GitHub version** of this project (all files + `.env.example` + this `README.md`) so you can push and deploy instantly on Render?
```
