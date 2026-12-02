# AGENT.md — Step-by-Step A4 HTML Guide Generator

## Module Overview

`generate_guide.py` generates self-contained, A4-printable HTML guides from:
1. **Chapter outline mode** (`--chapters chapter.txt`, or default when `chapter.txt` exists and no other input is given)
2. **Topic prompt mode** (`--topic "..."`)
3. **Markdown file mode** (`<input.md>`)

All AI-generated modes inject `SKILL.md` into the system prompt so the generated content follows the project's visual, structural, and technical-accuracy specification. All static HTML, CSS, prompt, and default metadata strings live in `templates/` rather than inside Python source code.

## Repository Structure

```text
M4-GenerateNotes/
├── AGENT.md                  # Agent instructions and architecture reference
├── SKILL.md                  # Design, structure, and writing specification for A4 HTML guides
├── generate_guide.py         # CLI entry point, chapter parser, LLM client, HTML renderer
├── chapter.txt               # Chapter & indented topic outline input
├── requirements.txt          # Python dependencies (Markdown, openai, python-dotenv)
├── .env / .env.example       # FreeLLMAPI credentials and model configuration
├── templates/
│   ├── guide.html            # Outer HTML5 document skeleton ({{TITLE}}, {{CSS}}, {{BODY}}, etc.)
│   ├── style.css             # Embedded A4 & responsive stylesheet
│   ├── system_prompt.txt     # System prompt template embedding {{SKILL_SPEC}} from SKILL.md
│   ├── chapter_prompt.txt    # User prompt template for chapter.txt entries
│   ├── user_prompt.txt       # User prompt template for --topic
│   └── defaults.json         # Default title, subtitle, tags, kicker, and footer suffix
├── .vscode/
│   ├── launch.json           # F5 debug/run configurations
│   └── settings.json         # Default .venv Python interpreter
├── examples/
│   └── sample_guide.md       # Sample Markdown input
└── output/                   # Generated .html files
```

## How `generate_guide.py` Works

1. **Configuration & Templates**:
   - `load_defaults()` reads `templates/defaults.json`.
   - `render_template()` replaces `{{TOKEN}}` placeholders in template files without interfering with CSS/HTML curly braces.
   - `build_system_prompt()` loads `templates/system_prompt.txt` and injects `SKILL.md` into `{{SKILL_SPEC}}`.
2. **Input Modes**:
   - **Chapters (`--chapters chapter.txt`)**: `parse_chapters()` reads unindented lines as chapter names and indented lines (spaces or tabs) as topics under the preceding chapter. Each chapter is sent to `generate_chapter_markdown()` using `templates/chapter_prompt.txt` and saved to `output/<chapter-slug>.html` (or `-o` path).
   - **Topic (`--topic`)**: `generate_topic_markdown()` uses `templates/user_prompt.txt` and writes to `output/<topic-slug>.html` (or `-o` path).
   - **Markdown (`input`)**: Reads a local `.md` file directly without calling the LLM and writes `.html`.
3. **LLM Integration (`call_llm`)**:
   - Loads `.env` via `python-dotenv`.
   - Uses `openai.OpenAI` with `FREELLMAPI_API_KEY`, `FREELLMAPI_BASE_URL` (default `https://apigw.nubeera.com/v1`), and `FREELLMAPI_MODEL` (overridable via `--model`).
4. **Rendering (`render_html_document`)**:
   - Extracts the H1 title (`extract_title()`), builds hero pills, optional workflow diagram (`workflow_html()`), converts Markdown/HTML blocks via `markdown.markdown(..., extensions=["tables", "fenced_code", "sane_lists", "nl2br"])`, and injects everything + `templates/style.css` into `templates/guide.html`.

## `chapter.txt` Format

Unindented lines define chapters; indented lines define topics belonging to the chapter above them:

```text
Chapter Name
 topic 1
 topic 2
```

Blank lines are ignored. Multiple chapters in one `chapter.txt` produce one HTML guide per chapter in `output/`.

## Running with VS Code (`F5`)

`.vscode/launch.json` defines three `debugpy` configurations using `.venv\Scripts\python.exe`:
1. **Generate Guide from chapter.txt** (default on `F5`) — runs `generate_guide.py --chapters chapter.txt`.
2. **Generate Guide from Active Markdown File** — runs `generate_guide.py` on the currently open `.md` file.
3. **Generate Guide from Topic Prompt** — prompts for `--topic` and generates an HTML guide.

## Agent Guidelines

- **Do not hardcode** HTML, CSS, or prompt strings in `generate_guide.py`; edit the corresponding file in `templates/`.
- **Keep `SKILL.md` as the source of truth** for guide structure, visual tokens, writing style, and safety rules.
- **Never commit secrets**: `.env` is gitignored; use `.env.example` for placeholders.
- **Verify changes** by running `.venv\Scripts\python.exe generate_guide.py --help` and testing Markdown rendering (`examples/sample_guide.md`) and `parse_chapters()` after edits.
