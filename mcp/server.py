#!/usr/bin/env python3
"""muse-persona MCP server (stdio, stdlib only).

Tools:
  list_characters    - characters with a video pack / example in this repo
  get_principles     - PRINCIPLES.md content
  list_categories    - wardrobe categories mentioned in SKILL.md
  validate_video_pack- check a pack directory against docs/video-pack.md
  export_video_pack  - copy/validate a pack and zip it for upload
"""
import json, os, re, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_IMAGES = [
    "face/*-01-face-front-*.png",
    "face/*-02-portrait-*.png",
    "fullbody/*-03-full-front-*.png",
    "fullbody/*-04-full-3q-*.png",
    "fullbody/*-05-full-back-*.png",
    "fullbody/*-06-halfbody-*.png",
    "first-frame/*-07-first-9x16-*.png",
    "first-frame/*-08-first-16x9-*.png",
    "transparent/*-09-transparent-*.png",
]
REQUIRED_TEXTS = ["README.md", "character.json", "prompt.md", "LICENSE.txt"]

TOOLS = [
    {"name": "list_characters", "description": "List characters that have an example video pack in this repo.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "get_principles", "description": "Return PRINCIPLES.md (character/wardrobe rules).",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "list_categories", "description": "List wardrobe categories from SKILL.md.",
     "inputSchema": {"type": "object", "properties": {}}},
    {"name": "validate_video_pack", "description": "Check a video pack directory against the v1 spec (9 required images + 4 texts).",
     "inputSchema": {"type": "object", "properties": {"pack_dir": {"type": "string"}}, "required": ["pack_dir"]}},
    {"name": "export_video_pack",
     "description": "Export a character video pack as a zip. Without source_dir, exports the repo example pack for the character. With source_dir, validates that directory first and only zips when complete (unless force=true).",
     "inputSchema": {"type": "object", "properties": {
         "character": {"type": "string", "description": "character name, e.g. masha"},
         "source_dir": {"type": "string", "description": "optional pack directory to export instead of the example"},
         "output_dir": {"type": "string", "description": "where to write the zip (default: current directory)"},
         "force": {"type": "boolean", "description": "zip even if required files are missing"}},
         "required": ["character"]}},
]

def validate(pack: Path):
    missing = []
    for pat in REQUIRED_IMAGES:
        if not list(pack.glob(pat)):
            missing.append(pat)
    for name in REQUIRED_TEXTS:
        if not (pack / name).is_file():
            missing.append(name)
    return {"pack_dir": str(pack), "complete": not missing, "missing": missing}

def call(name, args):
    if name == "list_characters":
        base = ROOT / "examples" / "video-pack"
        chars = sorted(p.name for p in base.iterdir() if p.is_dir()) if base.is_dir() else []
        return {"characters": chars}
    if name == "get_principles":
        p = ROOT / "PRINCIPLES.md"
        return {"principles": p.read_text(encoding="utf-8") if p.is_file() else ""}
    if name == "list_categories":
        p = ROOT / "SKILL.md"
        text = p.read_text(encoding="utf-8") if p.is_file() else ""
        m = re.search(r"normal categories \(([^)]+)\)", text)
        cats = m.group(1).split("/") if m else []
        return {"categories": cats}
    if name == "validate_video_pack":
        return validate(Path(args["pack_dir"]).expanduser())
    if name == "export_video_pack":
        character = args["character"].strip().lower()
        src = Path(args["source_dir"]).expanduser() if args.get("source_dir") else ROOT / "examples" / "video-pack" / character
        if not src.is_dir():
            return {"error": f"pack directory not found: {src}", "hint": "run list_characters or pass source_dir"}
        report = validate(src)
        if not report["complete"] and not args.get("force"):
            return {"exported": False, **report}
        out_dir = Path(args.get("output_dir") or ".").expanduser()
        out_dir.mkdir(parents=True, exist_ok=True)
        zip_path = out_dir / f"{character}-video-pack.zip"
        files = []
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
            for p in sorted(src.rglob("*")):
                if p.is_file():
                    arc = f"{character}-video-pack/{p.relative_to(src)}"
                    z.write(p, arc)
                    files.append(arc)
        return {"exported": True, "zip": str(zip_path), "files": files, **report}
    return {"error": f"unknown tool: {name}"}

def main():
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            req = json.loads(line)
        except json.JSONDecodeError:
            continue
        method, rid = req.get("method"), req.get("id")
        if method == "initialize":
            result = {"protocolVersion": "2024-11-05",
                      "capabilities": {"tools": {}},
                      "serverInfo": {"name": "muse-persona", "version": "1.0.0"}}
        elif method == "tools/list":
            result = {"tools": TOOLS}
        elif method == "tools/call":
            params = req.get("params") or {}
            try:
                out = call(params.get("name", ""), params.get("arguments") or {})
                result = {"content": [{"type": "text", "text": json.dumps(out, ensure_ascii=False)}],
                          "isError": "error" in out}
            except Exception as e:
                result = {"content": [{"type": "text", "text": json.dumps({"error": str(e)})}], "isError": True}
        elif method and method.startswith("notifications/"):
            continue
        else:
            result = {}
        if rid is not None:
            print(json.dumps({"jsonrpc": "2.0", "id": rid, "result": result}, ensure_ascii=False), flush=True)

if __name__ == "__main__":
    main()
