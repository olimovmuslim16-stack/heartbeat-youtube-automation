# HeartBeat AI Assistant (Groq)

This is a lightweight text assistant for the HeartBeat Music Official workflow.
It can draft original lyrics, Shorts scripts, titles, descriptions, tags, and
thumbnail briefs. It does **not** upload or publish videos.

## 1. Create an API key
1. Open https://console.groq.com/keys
2. Sign in and create an API key.
3. Copy it privately. Never paste it into chat, source code, README files, or a
   public GitHub repository.

Groq's free developer access has usage limits. Check the current limits and
pricing in your Groq console before use; availability and limits can change.

## 2. Set the key as an environment variable

macOS/Linux:
```bash
export GROQ_API_KEY="your-key"
```

Windows PowerShell:
```powershell
$env:GROQ_API_KEY="your-key"
```

Optional model override:
```bash
export GROQ_MODEL="llama-3.3-70b-versatile"
```

## 3. Run
Requires Python 3.9+; the script uses only the Python standard library.

```bash
python ai-assistant/assistant.py
```

Type `exit` to stop.

## Security
- Do not commit API keys or paste them into public issues.
- If a key is exposed, revoke it in the Groq console and create a new one.
- API usage is subject to provider rate limits and terms.
- This assistant only generates text. It does not spend video credits, upload,
  schedule, comment, or like anything.
