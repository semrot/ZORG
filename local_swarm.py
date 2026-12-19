"""Optional local multi-role AI workflow using a local Ollama server."""
from __future__ import annotations
import json, urllib.error, urllib.request

def ask(base_url, model, role, prompt):
    payload = {"model": model, "system": role + " Be concise, original, accurate, and do not invent facts.", "prompt": prompt, "stream": False, "options": {"temperature": 0.6, "num_predict": 700}}
    req = urllib.request.Request(base_url.rstrip("/") + "/api/generate", data=json.dumps(payload).encode(), headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=180) as response:
            result = json.loads(response.read().decode()).get("response", "").strip()
    except urllib.error.URLError as exc:
        raise RuntimeError("Cannot reach local Ollama. Install/run Ollama and pull a model first.") from exc
    if not result: raise RuntimeError("Local model returned an empty response.")
    return result

def run_local_swarm(idea, config):
    settings = config.get("local_ai", {})
    if not settings.get("enabled", False): raise RuntimeError("Local AI is disabled in config.json.")
    base, model = settings.get("base_url", "http://127.0.0.1:11434"), settings.get("model", "qwen2.5:7b")
    plan = ask(base, model, "MEGA ZORG Planner: define audience, one promise, factual angle.", f"Idea: {idea[chr(116)+chr(105)+chr(116)+chr(108)+chr(101)]}\nSeed: {idea[chr(104)+chr(111)+chr(111)+chr(107)]}\nMaterial: {idea[chr(98)+chr(111)+chr(100)+chr(121)]}")
    hooks = ask(base, model, "MEGA ZORG Hook Writer: give 3 immediate hooks, no intro or misleading clickbait.", f"Idea: {idea[chr(116)+chr(105)+chr(116)+chr(108)+chr(101)]}\nPlan: {plan}")
    draft = ask(base, model, "MEGA ZORG Script Writer: write a 20-35 second script with hook, escalation, payoff. Do not add unsupported facts.", f"Material: {idea[chr(98)+chr(111)+chr(100)+chr(121)]}\nPlan: {plan}\nHook options: {hooks}")
    final = ask(base, model, "MEGA ZORG Quality Editor: remove filler and unsupported claims; return only the improved script and flag uncertain facts.", f"Fact-check notes: {idea.get(chr(102)+chr(97)+chr(99)+chr(116)+chr(95)+chr(99)+chr(104)+chr(101)+chr(99)+chr(107), chr(86)+chr(101)+chr(114)+chr(105)+chr(102)+chr(121))}\nDraft: {draft}")
    return f"# {idea[chr(116)+chr(105)+chr(116)+chr(108)+chr(101)]}\n\n{final}\n\nHuman fact-check required: {idea.get(chr(102)+chr(97)+chr(99)+chr(116)+chr(95)+chr(99)+chr(104)+chr(101)+chr(99)+chr(107), chr(86)+chr(101)+chr(114)+chr(105)+chr(102)+chr(121))}\n"
