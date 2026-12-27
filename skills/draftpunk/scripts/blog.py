"""Python 3.9+ without external packages."""

import json
import re
import sys
import tempfile
import textwrap
import xml.etree.ElementTree as ET
import zipfile
from html import escape
from pathlib import Path


def find(topic):
    path = Path(__file__).resolve().parents[1] / "references" / "posts.jsonl"
    for line in path.read_text(encoding="utf8").splitlines():
        r = json.loads(line)
        if topic.lower() in (r["id"].lower(), r["type"], "all"):
            print(
                " | ".join(
                    str(r[k])
                    for k in (
                        "id",
                        "type",
                        "title",
                        "opening",
                        "structure",
                        "visual_advice",
                        "url",
                    )
                )
            )


def figure(path, title, *rows):
    if path.suffix != ".svg" or not 2 <= len(rows) <= 6 or len(title) > 36:
        raise SystemExit("Use .svg, 2–6 rows and a title up to 36 characters.")
    h = 136 + 126 * len(rows)
    svg = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{h}" viewBox="0 0 880 {h}" role="img" aria-labelledby="t"><title id="t">{escape(title)}</title>',
        '<rect width="100%" height="100%" rx="22" fill="#101e31"/>',
    ]

    def label(x, y, s, size, color, weight=400):
        svg.append(
            f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>'
        )

    label(40, 71, title, 34, "#f9fafb", 700)
    for j, row in enumerate(rows):
        key, sep, detail = row.partition("|")
        lines = textwrap.wrap(detail, 42)
        if not sep or not 0 < len(key) <= 12 or not 1 <= len(lines) <= 2:
            raise SystemExit(
                "Each row needs a short label|explanation (12 characters and two lines)."
            )
        y = 108 + j * 126
        accent = "#79ecd4" if j == len(rows) - 1 else "#accafa"
        svg.append(
            f'<rect x="32" y="{y}" width="816" height="106" rx="14" fill="#203750"/><rect x="32" y="{y + 18}" width="5" height="70" rx="2" fill="{accent}"/>'
        )
        label(58, y + 62, key, 24, accent, 700)
        for k, line in enumerate(lines):
            label(260, y + 61 - 16 * (len(lines) - 1) + 32 * k, line, 23, "#ffffff")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf8") as f:
        f.write("\n".join(svg + ["</svg>"]))


def check(path, allow_text=False):
    body = re.sub(
        r"(?ms)^\x60{3}[^\n]*\n.*?^\x60{3}[ \t]*$",
        "",
        path.read_text(encoding="utf-8-sig"),
    )
    errors = []
    if len(re.findall(r"^# .+", body, re.M)) != 1:
        errors.append("Expected one H1")
    imgs = re.findall(r"!\[([^\]]*)\]\(([^)]+)\)", body)
    if not imgs and not allow_text:
        errors.append("No inline Markdown image")
    assets = {}
    for alt, src in imgs:
        p = (path.parent / src).resolve()
        if not alt.strip():
            errors.append("Missing alt for " + src)
        if (
            not re.fullmatch(r"images/(?:[\w-]+/)*[\w.-]+", src)
            or not p.is_relative_to(path.resolve().parent / "images")
            or not p.is_file()
        ):
            errors.append("Missing or nonlocal image " + src)
            continue
        assets[src] = p
        data = p.read_bytes()
        ext = p.suffix.lower()
        if ext == ".svg":
            try:
                if ET.fromstring(data).tag.split("}")[-1] != "svg":
                    errors.append("Invalid SVG " + src)
            except ET.ParseError:
                errors.append("Malformed SVG " + src)
        elif not (
            data.startswith(
                {
                    ".png": b"\x89PNG\r\n\x1a\n",
                    ".jpg": b"\xff\xd8\xff",
                    ".jpeg": b"\xff\xd8\xff",
                    ".gif": b"GIF8",
                }.get(ext, b"UNSUPPORTED_FORMAT")
            )
            or (ext == ".webp" and data[8:12] == b"WEBP")
            or (ext == ".avif" and data[4:12] in (b"ftypavif", b"ftypavis"))
        ):
            errors.append("Check format " + src)
    if re.search(r"\b(TODO|TBD|FIXME)\b", body):
        errors.append("Unfinished text")
    if errors:
        raise SystemExit("\n".join(errors))
    print(
        f"OK: one H1, {len(imgs)} local image reference(s) with alt and basic format checks."
    )

    return body, assets


def pack(path, output, no_cover=False, prompt_only=False):
    body, assets = check(path, allow_text=prompt_only or no_cover)
    if output.suffix.lower() != ".zip" or output.exists():
        raise SystemExit("Choose a new .zip destination to preserve existing files.")
    if (
        not no_cover
        and not prompt_only
        and not re.search(
            r"(?m)^# [^\n]+\n\s*!\[[^\]]+\]\(images/cover\.(?:png|jpe?g|webp|svg)\)",
            body,
        )
    ):
        raise SystemExit(
            "Place images/cover.png, .jpg, .webp or .svg immediately below the H1."
        )
    if re.search(r"(?i)<img\b|!\[[^\]]*\]\[", body):
        raise SystemExit(
            "Use inline Markdown images or package the custom format separately."
        )
    rest = [name for name in assets if not name.startswith("images/cover.")]
    if not any(n.endswith((".png", ".jpg", ".jpeg", ".webp")) for n in rest):
        print(
            "Review: no body screenshot detected. Check real evidence or disclose its absence."
        )
    if not any(n.endswith(".svg") or "diagram-" in n for n in rest):
        print("Review: check for an original explanatory diagram.")
    if not re.search(r"\]\(https://github\.com/[\w.-]+/[\w.-]+", body):
        print(
            "Review: no GitHub repository link. Confirm relevance or use the official alternative."
        )
    files = {"blog.md": path, **assets}
    if prompt_only:
        prompt = path.parent / "image-prompts.md"
        if (
            prompt.is_symlink()
            or not prompt.is_file()
            or not prompt.read_text(encoding="utf8").strip()
        ):
            raise SystemExit("Provide a nonempty image-prompts.md beside blog.md")
        files["image-prompts.md"] = prompt
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        archive = Path(tmp) / "post.zip"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as z:
            for name, source in files.items():
                z.writestr(name, source.read_bytes())
        with zipfile.ZipFile(archive) as z:
            if z.testzip() or set(z.namelist()) != set(files):
                raise SystemExit("ZIP verification failed")
            extracted = Path(tmp) / "unpacked"
            z.extractall(extracted)
            for name, source in files.items():
                if (extracted / name).read_bytes() != source.read_bytes():
                    raise SystemExit("Extraction mismatch: " + name)
        with output.open("xb") as f:
            f.write(archive.read_bytes())
    print(f"Verified {output} with {len(assets)} local assets.")


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf8")
    if len(sys.argv) < 3:
        raise SystemExit(
            'find TYPE | check blog.md | pack blog.md OUTPUT.zip [--no-cover | --prompt-only] | figure images/name.svg TITLE "key|detail" "key|detail"'
        )
    mode, arg, *rest = sys.argv[1:]
    if mode == "find":
        find(arg)
    elif mode == "check":
        check(Path(arg))
    elif mode == "pack":
        if len(rest) not in (1, 2) or (
            len(rest) == 2 and rest[1] not in ("--no-cover", "--prompt-only")
        ):
            raise SystemExit("pack blog.md OUTPUT.zip [--no-cover | --prompt-only]")
        pack(
            Path(arg),
            Path(rest[0]),
            "--no-cover" in rest[1:],
            "--prompt-only" in rest[1:],
        )
    elif mode == "figure":
        figure(Path(arg), *rest)
    else:
        raise SystemExit("Unknown mode")
