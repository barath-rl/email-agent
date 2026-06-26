# 📧 Email Agent

An AI-powered email assistant built with **Flask**, **LangChain**, and **Google Gemini**. Describe what you want to say — the agent generates a professional email and sends it automatically via Gmail SMTP.

---

## ✨ Features

- 🤖 **AI Email Generation** — Uses Google Gemini 2.5 Flash to write polished emails from a simple prompt
- 📬 **Auto Send via Gmail** — Sends emails directly through Gmail SMTP
- 🔁 **Smart Retry Logic** — Automatically retries on transient API errors (429, 503, 500) with exponential backoff
- 🌐 **Web Interface** — Clean Flask UI to input recipient and message intent
- 🛡️ **Graceful Error Handling** — User-friendly error pages, never raw tracebacks

---

## 🗂️ Project Structure

```
email_agent/
├── agent/
│   ├── email_agent.py       # Core agent: orchestrates generation + sending
│   └── gemini_service.py    # Gemini LLM integration via LangChain
├── tools/
│   ├── __init__.py
│   └── email_tool.py        # LangChain tool: Gmail SMTP sender
├── templates/
│   ├── index.html           # Input form UI
│   └── result.html          # Result/status page
├── app.py                   # Flask web application
├── requirements.txt         # Python dependencies
└── .env                     # Environment variables (not committed)
```

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/barath-rl/email-agent.git
cd email-agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate  # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_google_gemini_api_key
EMAIL_ADDRESS=your_gmail_address@gmail.com
EMAIL_PASSWORD=your_gmail_app_password
```

> **Note:** Use a [Gmail App Password](https://myaccount.google.com/apppasswords), not your regular Gmail password. Enable 2-Factor Authentication first.

---

## 🚀 Running the App

```bash
python app.py
```

Then open your browser at: **http://127.0.0.1:5000**

---

## 🔑 Getting API Keys

| Key | Where to get it |
|-----|----------------|
| `GEMINI_API_KEY` | [Google AI Studio](https://aistudio.google.com/app/apikey) |
| `EMAIL_PASSWORD` | [Gmail App Passwords](https://myaccount.google.com/apppasswords) |

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| [Flask](https://flask.palletsprojects.com/) | Web framework |
| [LangChain](https://www.langchain.com/) | Agent & tool orchestration |
| [Google Gemini 2.5 Flash](https://ai.google.dev/) | AI email generation |
| [smtplib](https://docs.python.org/3/library/smtplib.html) | Gmail SMTP email sending |
| [python-dotenv](https://pypi.org/project/python-dotenv/) | Environment variable management |

---

## 📸 How It Works

1. User enters a **recipient email** and a **message intent** (e.g., *"Ask for a meeting tomorrow at 3pm"*)
2. The **Gemini LLM** generates a professional email with a subject and body
3. The **email tool** sends it via Gmail SMTP
4. The app displays the generated subject, body, and send status

---

## 📄 License

MIT License — feel free to use and modify.
