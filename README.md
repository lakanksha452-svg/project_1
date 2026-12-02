# Step-by-Step A4 HTML Guide Generator

A small Python command-line program that turns a Markdown guide into a polished, self-contained HTML document using the design rules in `SKILL.md`.

## Features

- Navy/blue/cyan gradient hero header
- Compact topic pills
- Responsive layout for desktop and mobile
- A4 print styling (open in a browser and use Print → Save as PDF)
- Workflow diagram generated from command-line stages
- Styled headings, tables, lists, blockquotes, and fenced code blocks
- All CSS embedded in the generated HTML
- No external fonts, images, JavaScript, or CSS dependencies

## Project files

```text
step_by_step_html_guide_generator/
├── SKILL.md
├── README.md
├── requirements.txt
├── generate_guide.py
├── examples/
│   └── sample_guide.md
└── output/
    └── (generated HTML files are saved here)
```

## 1. Install Python

Use Python 3.9 or later.

Check:

```powershell
py --version
```

## 2. Create and activate a virtual environment (recommended)

Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, you can run the program using the environment's Python executable directly:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## 3. Install dependency

```powershell
py -m pip install -r requirements.txt
```

Only the Python Markdown package is required. The rest uses Python's standard library.

## 4. Generate the sample HTML

From the project folder:

```powershell
py generate_guide.py examples/sample_guide.md -o output/sample_guide.html --title "Sample Deployment Guide" --subtitle "Deploy a sample application step by step." --tags "Python,Deployment,n8n" --workflow "Prepare,Configure,Deploy,Verify"
```

Open `output/sample_guide.html` in Chrome or Edge.

## 5. Generate your own guide

1. Copy `examples/sample_guide.md` and rename it, for example `my_guide.md`.
2. Replace the sample instructions with your own guide content.
3. Use Markdown headings, numbered steps, tables, and fenced code blocks.
4. Run:

```powershell
py generate_guide.py my_guide.md -o output/my_guide.html --title "My Technical Guide" --subtitle "Short description of the result." --tags "Python,Cloud,Automation" --workflow "Start,Configure,Test,Finish"
```

### Command options

| Option | Purpose |
|---|---|
| `input` | Required Markdown source file |
| `-o`, `--output` | Output HTML path |
| `--title` | Override document title; otherwise first Markdown H1 is used |
| `--subtitle` | Short text below the title |
| `--tags` | Comma-separated hero pills |
| `--workflow` | Comma-separated workflow stages shown as a diagram |
| `--kicker` | Small uppercase label above the title |

Example without a workflow diagram:

```powershell
py generate_guide.py my_guide.md -o output/my_guide.html --tags "Linux,DevOps"
```

## 6. Markdown authoring example

```markdown
# Install a Python Application

## 1. Prerequisites

- Python installed
- Project source code
- Terminal access

## 2. Create a virtual environment

1. Open PowerShell.
2. Run the command:

   ```powershell
   py -m venv .venv
   ```

3. Activate it:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

## 3. Configure the application

| Setting | Value |
|---|---|
| Environment | Development |
| Port | 8000 |

> **Important:** Keep passwords and API keys out of source files.

## 4. Verify

Run the application and confirm it starts successfully.
```

## How the skill is used

`SKILL.md` is the reusable design and writing specification. It describes the visual style, A4 layout, concise step-based writing, accuracy rules, and delivery checklist. The Python generator implements the reusable HTML/CSS layout and converts your Markdown guide content into HTML.

The generator does not call an AI model and does not invent guide content. You write the technical steps in Markdown, then the program formats them. To have an AI write the technical content too, provide your preferred model/API integration separately.

## Troubleshooting

### `No module named markdown`

Install the dependency:

```powershell
py -m pip install -r requirements.txt
```

### Input file not found

Run the command from the project directory, or provide the full path to the Markdown file.

### HTML opens but content is missing

Check that the Markdown file contains normal Markdown headings and content. Use triple backticks around code blocks.

### PowerShell does not recognize `py`

Try `python` instead of `py` if Python is on your PATH.

## Security

- Do not put real API keys, passwords, or bot tokens in Markdown source files.
- Use placeholders such as `YOUR_API_KEY`.
- Review the generated HTML before sharing it.
