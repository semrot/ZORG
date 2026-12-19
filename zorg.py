"""MEGA ZORG: free-first local Shorts workflow."""
from __future__ import annotations
import argparse, json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONFIG = ROOT / "config.json"
IDEAS = ROOT / "content" / "ideas.json"

def load_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def load_ideas():
    return load_json(IDEAS)

def safe_id(value):
    value = re.sub(r"[^a-zA-Z0-9_-]", "", value)
    if not value:
        raise ValueError("Invalid idea ID")
    return value

def get_idea(idea_id):
    for idea in load_ideas():
        if idea["id"] == idea_id:
            return idea
    raise SystemExit(f"Unknown idea: {idea_id}")

# Small role-based agents. The default implementation is deterministic and costs $0.
def planner(idea): return {"idea": idea, "goal": "one clear payoff for one defined audience"}
def hook_writer(idea): return idea["hook"].strip()
def script_editor(idea):
    return (hook_writer(idea) + "\n\n" + idea["body"].strip() +
            "\n\nThat’s the surprising part. Follow for more quick explainers.\n")
def producer_check():
    cfg = load_json(CONFIG)
    missing = [p for p in [cfg["video"]["background_video"], cfg["video"]["voiceover"]]
               if not (ROOT / p).exists()]
    return missing

def cmd_plan(_):
    print("MEGA ZORG — local production roles")
    for role, task in [
        ("Planner", "selects an idea and audience promise"),
        ("Hook Writer", "creates an immediate opening"),
        ("Script Editor", "writes a concise original script"),
        ("Producer", "assembles approved footage, narration and captions"),
        ("Quality Gate", "checks facts, rights, pacing and export"),
        ("Publisher", "uploads only after explicit opt-in")]:
        print(f"- {role}: {task}")
    print("\nIdeas:")
    for idea in load_ideas():
        print(f"- {idea['id']}: {idea['title']} [{idea.get('status','idea')}]")

def cmd_draft(args):
    idea = planner(get_idea(args.idea_id))["idea"]
    out = ROOT / "output" / "scripts"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{safe_id(args.idea_id)}.md"
    path.write_text(f"# {idea['title']}\n\n{script_editor(idea)}\nFact-check notes: {idea.get('fact_check','Add reputable sources before publishing.')}\n", encoding="utf-8")
    print(f"Draft saved: {path}")

def cmd_ai_draft(args):
    from local_swarm import run_local_swarm
    idea = get_idea(args.idea_id)
    result = run_local_swarm(idea, load_json(CONFIG))
    out = ROOT / "output" / "scripts"
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"{safe_id(args.idea_id)}-ai.md"
    path.write_text(result, encoding="utf-8")
    print(f"Local AI swarm draft saved: {path}")
    print("Human fact-check and review are required before production.")
def cmd_check(_):
    cfg = load_json(CONFIG)
    print("Python:", sys.version.split()[0])
    print("FFmpeg:", shutil.which("ffmpeg") or "NOT FOUND")
    print("Ideas:", len(load_ideas()))
    print("YouTube upload enabled:", cfg["youtube"]["upload_enabled"])
    missing = producer_check()
    print("Missing media:", ", ".join(missing) if missing else "none")
    return 0

def cmd_render(args):
    cfg = load_json(CONFIG)
    video = cfg["video"]
    source, voice = ROOT / video["background_video"], ROOT / video["voiceover"]
    if not shutil.which("ffmpeg"): raise SystemExit("Install FFmpeg and add it to PATH.")
    if not source.is_file(): raise SystemExit(f"Add your licensed video at {source}")
    if not voice.is_file(): raise SystemExit(f"Add your narration at {voice}")
    output = ROOT / "output"
    output.mkdir(exist_ok=True)
    dest = output / f"{safe_id(args.idea_id)}.mp4"
    cmd = ["ffmpeg","-y","-stream_loop","-1","-i",str(source),"-i",str(voice),
           "-t",str(video["duration_seconds"]),"-vf",
           f"scale={video['width']}:{video['height']}:force_original_aspect_ratio=increase,crop={video['width']}:{video['height']},fps={video['fps']}",
           "-c:v","libx264","-preset","veryfast","-pix_fmt","yuv420p","-c:a","aac","-shortest",str(dest)]
    subprocess.run(cmd, check=True)
    print(f"Rendered {dest}. Review it and add/check captions before publishing.")

def cmd_upload(args):
    cfg = load_json(CONFIG)
    if not cfg["youtube"]["upload_enabled"]:
        raise SystemExit("Upload is OFF. Review code and set youtube.upload_enabled=true yourself to opt in.")
    try:
        from googleapiclient.discovery import build
        from googleapiclient.http import MediaFileUpload
        from google_auth_oauthlib.flow import InstalledAppFlow
    except ImportError:
        raise SystemExit('Install optional dependencies: pip install -e ".[youtube]"')
    client = ROOT / cfg["youtube"]["client_secrets"]
    if not client.is_file(): raise SystemExit("OAuth client JSON missing; never commit it.")
    flow = InstalledAppFlow.from_client_secrets_file(str(client), ["https://www.googleapis.com/auth/youtube.upload"])
    credentials = flow.run_local_server(port=0)
    idea = get_idea(args.idea_id) if args.idea_id else None
    title = idea["title"] if idea else Path(args.video).stem
    description = script_editor(idea) if idea else "Original short-form video."
    youtube = build("youtube","v3",credentials=credentials)
    response = youtube.videos().insert(
        part="snippet,status",
        body={"snippet":{"title":title[:100],"description":description[:4500]+"\n#Shorts","categoryId":"27"},
              "status":{"privacyStatus":"private","selfDeclaredMadeForKids":False}},
        media_body=MediaFileUpload(args.video,resumable=True)
    ).execute()
    print("Uploaded privately. Video ID:", response.get("id"))

def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd",required=True)
    for name, fn in [("plan",cmd_plan),("check",cmd_check)]:
        p=sub.add_parser(name); p.set_defaults(run=fn)
    p=sub.add_parser("draft"); p.add_argument("--idea-id",required=True); p.set_defaults(run=cmd_draft)
    p=sub.add_parser("render"); p.add_argument("--idea-id",required=True); p.set_defaults(run=cmd_render)
    p=sub.add_parser("ai-draft"); p.add_argument("--idea-id",required=True); p.set_defaults(run=cmd_ai_draft)
    p=sub.add_parser("upload"); p.add_argument("--video",required=True); p.add_argument("--idea-id"); p.set_defaults(run=cmd_upload)
    args=parser.parse_args(); result=args.run(args)
    if isinstance(result,int): raise SystemExit(result)
if __name__=="__main__": main()
