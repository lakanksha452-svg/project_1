#!/usr/bin/env python3
"""Generate a styled A4 HTML guide from Markdown, a topic, or chapter.txt."""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
from pathlib import Path

try:
    import markdown
except ImportError:
    print("Missing dependency: Markdown. Run: python -m pip install -r requirements.txt", file=sys.stderr)
    raise SystemExit(1)

try:
    from dotenv import load_dotenv
except ImportError:
    print("Missing dependency: python-dotenv. Run: python -m pip install -r requirements.txt", file=sys.stderr)
    raise SystemExit(1)


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_TEMPLATES_DIR = BASE_DIR / "templates"
DEFAULT_SKILL_PATH = BASE_DIR / "SKILL.md"
DEFAULT_CHAPTERS_PATH = BASE_DIR / "chapter.txt"


def load_text(path: Path, label: str) -> str:
    if not path.exists():
        raise FileNotFoundError(f"{label} not found: {path}")
    return path.read_text(encoding="utf-8")


def load_defaults(templates_dir: Path) -> dict[str, str]:
    defaults_path = templates_dir / "defaults.json"
    return json.loads(load_text(defaults_path, "Defaults template"))


def render_template(template: str, replacements: dict[str, str]) -> str:
    result = template
    for key, value in replacements.items():
        result = result.replace(f"{{{{{key}}}}}", value)
    return result


def slugify(text: str, fallback: str = "guide") -> str:
    slug = re.sub(r"[^a-zA-Z0-9_-]+", "-", text).strip("-").lower()[:60]
    return slug or fallback


def parse_chapters(path: Path) -> list[tuple[str, list[str]]]:
    """Parse chapter.txt where unindented lines are chapters and indented lines are topics."""
    raw = load_text(path, "Chapters file")
    chapters: list[tuple[str, list[str]]] = []
    current_chapter: str | None = None
    current_topics: list[str] = []

    for line in raw.splitlines():
        if not line.strip():
            continue
        if line[0].isspace():
            topic = line.strip()
            if current_chapter is None:
                current_chapter = "Chapter 1"
            current_topics.append(topic)
        else:
            if current_chapter is not None:
                chapters.append((current_chapter, current_topics))
            current_chapter = line.strip()
            current_topics = []

    if current_chapter is not None:
        chapters.append((current_chapter, current_topics))

    if not chapters:
        raise ValueError(f"No chapters found in {path}")
    return chapters


def parse_args(defaults: dict[str, str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create a professional A4 HTML guide from Markdown, --topic, or --chapters."
    )
    parser.add_argument("input", nargs="?", type=Path, help="Markdown source file (Markdown mode)")
    parser.add_argument("-o", "--output", type=Path, help="Output HTML file or directory")
    parser.add_argument("--chapters", type=Path, help="Chapter/topic outline file (e.g. chapter.txt)")
    parser.add_argument("--topic", help="Topic for AI-generated guide content")
    parser.add_argument("--instructions", default="", help="Extra instructions for AI generation")
    parser.add_argument("--title", help="Document title (defaults to first H1 or chapter name)")
    parser.add_argument("--subtitle", default=defaults["subtitle"])
    parser.add_argument("--tags", default=None, help="Comma-separated header pills")
    parser.add_argument("--workflow", default="", help="Comma-separated workflow stages, e.g. Trigger,Process,Output")
    parser.add_argument("--kicker", default=defaults["kicker"])
    parser.add_argument("--save-markdown", type=Path, help="Optionally save AI-generated Markdown to this path")
    parser.add_argument("--model", help="Override FREELLMAPI_MODEL from .env")
    parser.add_argument("--skill", type=Path, default=DEFAULT_SKILL_PATH, help="Path to SKILL.md specification")
    parser.add_argument("--templates-dir", type=Path, default=DEFAULT_TEMPLATES_DIR, help="Path to templates directory")
    return parser.parse_args()


def call_llm(system_prompt: str, user_prompt: str, model_override: str | None) -> str:
    """Generate guide content through the OpenAI-compatible FreeLLMAPI endpoint."""
    load_dotenv()

    api_key = os.getenv("FREELLMAPI_API_KEY")
    base_url = os.getenv("FREELLMAPI_BASE_URL", "https://apigw.nubeera.com/v1")
    model = model_override or os.getenv("FREELLMAPI_MODEL")

    if not api_key:
        raise RuntimeError("FREELLMAPI_API_KEY is missing. Add it to your .env file.")
    if not model:
        raise RuntimeError("FREELLMAPI_MODEL is missing. Set the chat model ID from your FreeLLMAPI dashboard in .env.")

    try:
        from openai import OpenAI
    except ImportError:
        raise RuntimeError("Missing dependency: openai. Run: python -m pip install -r requirements.txt")

    client = OpenAI(api_key=api_key, base_url=base_url)
    print(f"Generating guide content with model: {model} ...")
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.4,
    )

    content = response.choices[0].message.content
    if not content or not content.strip():
        raise RuntimeError("The API returned an empty response.")
    return content.strip()


def build_system_prompt(templates_dir: Path, skill_path: Path) -> str:
    system_template = load_text(templates_dir / "system_prompt.txt", "System prompt template")
    skill_spec = load_text(skill_path, "Skill specification")
    return render_template(system_template, {"SKILL_SPEC": skill_spec})


def generate_topic_markdown(
    topic: str,
    extra_instructions: str,
    model_override: str | None,
    templates_dir: Path,
    skill_path: Path,
) -> str:
    system_prompt = build_system_prompt(templates_dir, skill_path)
    user_template = load_text(templates_dir / "user_prompt.txt", "User prompt template")
    extra_block = f"\nAdditional instructions:\n{extra_instructions.strip()}" if extra_instructions.strip() else ""
    user_prompt = render_template(
        user_template,
        {"TOPIC": topic.strip(), "EXTRA_INSTRUCTIONS": extra_block},
    )
    return call_llm(system_prompt, user_prompt, model_override)


def generate_chapter_markdown(
    chapter_name: str,
    topics: list[str],
    extra_instructions: str,
    model_override: str | None,
    templates_dir: Path,
    skill_path: Path,
) -> str:
    system_prompt = build_system_prompt(templates_dir, skill_path)
    chapter_template = load_text(templates_dir / "chapter_prompt.txt", "Chapter prompt template")
    topics_list = "\n".join(f"- {topic}" for topic in topics) if topics else "- General overview"
    extra_block = f"\nAdditional instructions:\n{extra_instructions.strip()}" if extra_instructions.strip() else ""
    user_prompt = render_template(
        chapter_template,
        {
            "CHAPTER_NAME": chapter_name,
            "TOPICS_LIST": topics_list,
            "EXTRA_INSTRUCTIONS": extra_block,
        },
    )
    return call_llm(system_prompt, user_prompt, model_override)


def extract_title(markdown_text: str, override: str | None, fallback: str) -> tuple[str, str]:
    if override:
        return override, markdown_text
    match = re.search(r"(?m)^#\s+(.+?)\s*$", markdown_text)
    if match:
        title = match.group(1).strip()
        markdown_text = markdown_text[:match.start()] + markdown_text[match.end():]
        return title, markdown_text
    return fallback, markdown_text


def workflow_html(stages: list[str]) -> str:
    if not stages:
        return ""
    pieces = []
    for index, stage in enumerate(stages):
        pieces.append(f'<div class="dnode">{html.escape(stage)}</div>')
        if index < len(stages) - 1:
            pieces.append('<span class="arrow">→</span>')
    return '<div class="diagram" aria-label="Workflow diagram">' + "".join(pieces) + "</div>"


def render_body(source: str) -> str:
    return markdown.markdown(
        source,
        extensions=["tables", "fenced_code", "sane_lists", "nl2br"],
        output_format="html5",
    )


def render_html_document(
    *,
    source: str,
    title_override: str | None,
    fallback_title: str,
    subtitle: str,
    tags_csv: str,
    workflow_csv: str,
    kicker: str,
    templates_dir: Path,
    defaults: dict[str, str],
) -> str:
    css = load_text(templates_dir / "style.css", "CSS template")
    guide_template = load_text(templates_dir / "guide.html", "HTML guide template")

    title, cleaned_source = extract_title(source, title_override, fallback_title)
    tags = [tag.strip() for tag in tags_csv.split(",") if tag.strip()]
    pills = "".join(f'<span class="pill">{html.escape(tag)}</span>' for tag in tags)
    workflow = workflow_html([x.strip() for x in workflow_csv.split(",") if x.strip()])
    body = render_body(cleaned_source)
    footer = f"{html.escape(title)} · {html.escape(defaults['footer_suffix'])}"

    return render_template(
        guide_template,
        {
            "TITLE": html.escape(title),
            "CSS": css,
            "KICKER": html.escape(kicker),
            "SUBTITLE": html.escape(subtitle),
            "PILLS": pills,
            "WORKFLOW": workflow,
            "BODY": body,
            "FOOTER": footer,
        },
    )


def write_output(path: Path, content: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    print(f"HTML guide created: {path.resolve()}")


def main() -> None:
    defaults = load_defaults(DEFAULT_TEMPLATES_DIR)
    args = parse_args(defaults)

    templates_dir = args.templates_dir
    if templates_dir != DEFAULT_TEMPLATES_DIR:
        defaults = load_defaults(templates_dir)

    tags_default = args.tags if args.tags is not None else defaults["tags"]

    chapters_path = args.chapters
    if not args.input and not args.topic and not chapters_path and DEFAULT_CHAPTERS_PATH.exists():
        chapters_path = DEFAULT_CHAPTERS_PATH

    if chapters_path:
        try:
            chapters = parse_chapters(chapters_path)
        except Exception as exc:
            print(f"Failed to read chapters from {chapters_path}: {exc}", file=sys.stderr)
            raise SystemExit(2)

        multi = len(chapters) > 1
        for chapter_name, topics in chapters:
            try:
                source = generate_chapter_markdown(
                    chapter_name,
                    topics,
                    args.instructions,
                    args.model,
                    templates_dir,
                    args.skill,
                )
            except Exception as exc:
                print(f"AI generation failed for '{chapter_name}': {exc}", file=sys.stderr)
                raise SystemExit(3)

            slug = slugify(chapter_name, "chapter-guide")
            if args.save_markdown:
                md_path = (
                    args.save_markdown / f"{slug}.md"
                    if multi or args.save_markdown.is_dir()
                    else args.save_markdown
                )
                md_path.parent.mkdir(parents=True, exist_ok=True)
                md_path.write_text(source, encoding="utf-8")
                print(f"Markdown saved: {md_path.resolve()}")

            if args.output and not multi and args.output.suffix.lower() == ".html":
                out_path = args.output
            elif args.output:
                out_path = args.output / f"{slug}.html"
            else:
                out_path = Path("output") / f"{slug}.html"

            chapter_tags = args.tags if args.tags is not None else (", ".join(topics[:5]) if topics else tags_default)
            document = render_html_document(
                source=source,
                title_override=args.title or chapter_name,
                fallback_title=chapter_name,
                subtitle=args.subtitle,
                tags_csv=chapter_tags,
                workflow_csv=args.workflow,
                kicker=args.kicker,
                templates_dir=templates_dir,
                defaults=defaults,
            )
            write_output(out_path, document)
        return

    if args.topic:
        try:
            source = generate_topic_markdown(
                args.topic,
                args.instructions,
                args.model,
                templates_dir,
                args.skill,
            )
        except Exception as exc:
            print(f"AI generation failed: {exc}", file=sys.stderr)
            raise SystemExit(3)

        if args.save_markdown:
            args.save_markdown.parent.mkdir(parents=True, exist_ok=True)
            args.save_markdown.write_text(source, encoding="utf-8")
            print(f"Markdown saved: {args.save_markdown.resolve()}")

        default_output = Path("output") / slugify(args.topic, "ai-guide")
        out_path = args.output or default_output.with_suffix(".html")
    else:
        if not args.input:
            print("Provide a Markdown input file, --topic \"Your topic\", or --chapters chapter.txt.", file=sys.stderr)
            raise SystemExit(2)
        if not args.input.exists():
            print(f"Input file not found: {args.input}", file=sys.stderr)
            raise SystemExit(2)
        source = args.input.read_text(encoding="utf-8")
        out_path = args.output or args.input.with_suffix(".html")

    document = render_html_document(
        source=source,
        title_override=args.title,
        fallback_title=defaults["title"],
        subtitle=args.subtitle,
        tags_csv=tags_default,
        workflow_csv=args.workflow,
        kicker=args.kicker,
        templates_dir=templates_dir,
        defaults=defaults,
    )
    write_output(out_path, document)


if __name__ == "__main__":
    main()
