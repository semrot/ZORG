"""Optional local multi-role AI workflow using a local Ollama server."""
from __future__ import annotations

import json
import urllib.error
import urllib.request


def ask(base_url: str, model: str, role: str, prompt: str) -> str:
    payload = {
        "model": model,
        "system": role + " Be concise, original, accurate, and do not invent facts.",
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.6, "num_predict": 700},
    }
    request = urllib.request.Request(
        base_url.rstrip("/") + "/api/generate",
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8")).get("response", "").strip()
    except urllib.error.URLError as exc:
        raise RuntimeError("Cannot reach local Ollama. Install/run Ollama and pull a model first.") from exc
    if not result:
        raise RuntimeError("Local model returned an empty response.")
    return result


def run_local_swarm(idea: dict, config: dict) -> str:
    settings = config.get("local_ai", {})
    if not settings.get("enabled", False):
        raise RuntimeError("Local AI is disabled in config.json.")
    base_url = settings.get("base_url", "http://127.0.0.1:11434")
    model = settings.get("model", "qwen2.5:7b")
    title, hook, body = idea["title"], idea["hook"], idea["body"]
    fact_check = idea.get("fact_check", "Verify every factual claim with reputable sources.")

    plan = ask(base_url, model, "MEGA ZORG Planner: define audience, one promise, and factual angle.",
               f"Idea: {title}\nSeed hook: {hook}\nSource material: {body}")
    hooks = ask(base_url, model, "MEGA ZORG Hook Writer: give 3 immediate hooks, no intro or misleading clickbait.",
                f"Idea: {title}\nPlan: {plan}")
    draft = ask(base_url, model, "MEGA ZORG Script Writer: write a 20-35 second script with hook, escalation, and payoff. Do not add unsupported facts.",
                f"Source material: {body}\nPlan: {plan}\nHook options: {hooks}")
    final = ask(base_url, model, "MEGA ZORG Quality Editor: remove filler and unsupported claims; return only the improved script and flag uncertain facts.",
                f"Fact-check notes: {fact_check}\nDraft: {draft}")
    return f"# {title}\n\n{final}\n\nHuman fact-check required: {fact_check}\n"
