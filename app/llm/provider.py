
import os, requests
def complete(prompt: str, model: str|None=None, max_tokens: int = 900, system: str|None=None):
    api_key = os.getenv("OPENAI_API_KEY")
    model = model or os.getenv("MODEL","gpt-4o-mini")
    if not api_key:
        # Friendly fallback
        return f"<h1>Demo Content</h1><p>No OPENAI_API_KEY set; showing placeholder for: {prompt[:120]}...</p>"
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type":"application/json"}
    payload = {
        "model": model,
        "messages": [
            {"role":"system","content": system or "You are a helpful SEO writer who produces useful, original, structured content."},
            {"role":"user","content": prompt}
        ],
        "max_tokens": max_tokens,
        "temperature": 0.7
    }
    r = requests.post("https://api.openai.com/v1/chat/completions", json=payload, headers=headers, timeout=60)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]
