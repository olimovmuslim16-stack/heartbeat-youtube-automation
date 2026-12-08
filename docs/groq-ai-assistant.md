# Groq AI Assistant Integration

The repository includes a small command-line assistant at
`ai-assistant/assistant.py`.

- Provider: Groq API (OpenAI-compatible chat completions endpoint)
- Default model: `llama-3.3-70b-versatile`
- Secret name: `GROQ_API_KEY`
- Key storage: environment variable only; never commit the key
- Scope: text generation for channel planning and SEO
- Excluded: video rendering, paid credit usage, YouTube publishing

See [the assistant README](../ai-assistant/README.md) for setup steps.
