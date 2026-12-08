#!/usr/bin/env python3
"""Small, interactive Groq-powered assistant for HeartBeat Music Official.

Set GROQ_API_KEY in the environment before running. Never hard-code API keys.
"""
import json
import os
import sys
import urllib.error
import urllib.request

API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-120b")

SYSTEM_PROMPT = """You are the practical content assistant for the YouTube channel
HeartBeat Music Official. The audience is in the United States and all viewer-facing
content must be natural US English. Help with original song ideas, lyrics, video
concepts, Shorts scripts, titles, descriptions, tags, and thumbnail briefs.
Be concise and practical. Never claim that a video was uploaded or published.
Never claim that music is copyright-free without verified license evidence.
Do not initiate purchases, paid generation, uploads, comments, likes, or scheduling.
If asked for children's content, keep it age-appropriate and safe.
The user may speak Uzbek; explain operational instructions in simple Uzbek, while
creating channel-facing copy in English unless asked otherwise.
"""

def ask_groq(messages):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY topilmadi. API kalitini GitHub'ga yozmang; "
            "kompyuter/ish muhiti Environment Variables bo'limiga kiriting."
        )

    payload = json.dumps({
        "model": MODEL,
        "messages": messages,
        "temperature": 0.7,
        "max_tokens": 1200
    }).encode("utf-8")

    request = urllib.request.Request(
        API_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "HeartBeatMusicAssistant/1.0",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        details = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Groq API xatosi ({exc.code}): {details}") from exc
    except urllib.error.URLError as exc:
        raise RuntimeError(f"Internet/API ulanish xatosi: {exc.reason}") from exc

    return data["choices"][0]["message"]["content"].strip()

def main():
    print("HeartBeat Music Official — AI yordamchi")
    print("Savolingizni yozing. Chiqish uchun: exit")
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    while True:
        try:
            user_text = input("\nSiz: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nXayr!")
            break

        if user_text.lower() in {"exit", "quit", "chiqish"}:
            print("Xayr!")
            break
        if not user_text:
            continue

        messages.append({"role": "user", "content": user_text})
        try:
            answer = ask_groq(messages)
            messages.append({"role": "assistant", "content": answer})
            print(f"\nAI: {answer}")
        except Exception as exc:
            messages.pop()
            print(f"\nXatolik: {exc}", file=sys.stderr)

if __name__ == "__main__":
    main()
