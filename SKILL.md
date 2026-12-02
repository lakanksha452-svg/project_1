# Skill: Create Step-by-Step A4 HTML Guides

## Purpose
Create a polished, self-contained HTML guide that follows the visual design, layout, and practical step-by-step style of the user's preferred guide: **Telegram Voice-to-Text Bot – Option A**.

Use this skill whenever the user asks for a practical technical guide, implementation walkthrough, setup procedure, or similar document in HTML, unless they request a different design.

## Output requirements
- Deliver **one complete `.html` file** as the primary artifact.
- The HTML must be self-contained: embed all CSS in a `<style>` block. Do not require external CSS, JavaScript, fonts, images, or libraries.
- Use semantic HTML5 and include `lang`, UTF-8 charset, and responsive viewport metadata.
- Make the document suitable for both browser viewing and A4 printing/PDF export.
- Provide a verified download link to the generated file.
- Do not create a PDF unless the user also requests one.

## Visual design to reproduce
Use a modern, professional technology-document style:
- Page background: very light cool grey-blue.
- Main document: white sheet, centered, with subtle shadow on screen.
- Hero/header: deep navy-to-blue/cyan gradient, white title, short subtitle, small uppercase kicker, and compact topic pills.
- Content: generous but efficient spacing, dark navy headings, blue accents, thin cool-grey borders.
- Steps: rounded white cards with light borders; each card has a dark numbered square, concise title, and optional small green status tag.
- Tables: compact, readable, light blue-grey header row, thin borders, left-aligned cells.
- Code: dark navy code panels with light text, monospace font, preserved whitespace, and wrapping for long lines.
- Callouts: blue for notes, green for success, amber for warnings.
- Workflow diagrams: simple HTML/CSS boxes and arrows; no image assets required.
- Footer: subtle grey footer with document title/context.
- Avoid decorative clutter, emoji, excessive icons, and unnecessary large empty spaces.

## Required page structure
Adapt section names and number of steps to the task, but prefer this structure:

1. **Hero**
   - Short practical title.
   - One-sentence outcome statement.
   - Small technology/topic pills.

2. **Workflow overview**
   - One concise summary callout.
   - A clear left-to-right or top-to-bottom flow diagram showing the main stages.

3. **Prerequisites**
   - Only required accounts, tools, hardware, software, credentials, or files.
   - Keep this short. Do not add theory.

4. **Setup / configuration**
   - Present each task as a numbered step card.
   - Give exact UI navigation and actions.
   - Include field/value tables for configuration screens.
   - Include expressions, commands, code, or config snippets in copyable code blocks.
   - Explain only what is needed to complete the step.

5. **Final workflow / architecture**
   - Show how all components connect.
   - Include a compact data-flow or settings summary if useful.

6. **Test and activate**
   - Give a short ordered validation procedure.
   - State the expected successful result.

7. **Troubleshooting**
   - Use a compact table: symptom/error → what to check/fix.
   - Include only likely, task-relevant issues.

8. **Final checklist**
   - Short verification table or checklist.
   - Include security reminders when credentials or sensitive data are involved.

Do not force sections that do not apply. For a small task, use fewer sections while retaining the visual language.

## Writing style
- Be concise, direct, practical, and beginner-friendly.
- Focus on **what to click, what to enter, what to paste, and what result to verify**.
- Avoid theory, background essays, long explanations, and generic filler.
- Use numbered steps in execution order.
- Use exact field names, node names, menu labels, commands, paths, expressions, and configuration values when known.
- Put each code/config snippet in its own code block with the correct language where practical.
- Use tables for settings; do not bury configuration values in paragraphs.
- State expected output immediately after the step that produces it.
- Clearly label assumptions and version-dependent UI labels.
- Never invent credentials, API keys, endpoint paths, model IDs, test results, or configuration values.
- If a required detail is unknown, ask one concise clarification or mark it clearly as a value the user must obtain.
- Distinguish verified settings from examples/placeholders.
- Preserve the user's chosen option/scope. Do not add alternative approaches or extra branches unless requested.

## Technical accuracy and safety
- Do not include real secrets in generated files. Use placeholders such as `YOUR_API_KEY`.
- Warn users to rotate keys if they have exposed them in screenshots or shared text.
- Do not claim a file extension change converts/re-encodes media. Explain metadata-only changes accurately.
- Do not imply a model is available or enabled unless confirmed by the user's source/configuration.
- For API examples, show the correct distinction between gateway credentials and upstream provider credentials when relevant.
- Avoid unsupported claims about provider quotas, endpoints, or model names. Mark values as specific to the user's verified setup.
- When the user supplies screenshots, files, or configuration details, use those as the source of truth. Do not silently replace them with guessed settings.
- Keep links clean; never append `?utm_source=chatgpt.com`.

## HTML/CSS implementation guidance
Use a structure similar to:
```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Document title</title>
  <style>
    /* All styling embedded here */
  </style>
</head>
<body>
  <div class="sheet">
    <header class="hero">...</header>
    <main class="content">...</main>
    <footer class="footer">...</footer>
  </div>
</body>
</html>
```

Recommended CSS design tokens:
```css
:root {
  --navy: #10243a;
  --blue: #2563eb;
  --cyan: #06b6d4;
  --green: #15803d;
  --ink: #243447;
  --muted: #64748b;
  --line: #dbe3ec;
  --pale: #f3f7fb;
}
```

Recommended visual patterns:
- `.sheet`: centered white document, max-width around 980px, subtle shadow.
- `.hero`: navy/blue/cyan gradient, white text, generous padding.
- `.content`: readable padding around 30–48px on desktop, reduced on mobile.
- `.step`: rounded bordered card with numbered step marker.
- `.diagram`, `.node`, `.arrow`: CSS-only workflow diagram.
- `.call`, `.call.green`, `.call.warn`: informational, success, warning callouts.
- `table`, `th`, `td`: compact settings tables.
- `pre`, `code`: dark code blocks and inline monospace labels.

Print CSS:
```css
@page { size: A4; margin: 15mm; }
@media print {
  body { background: #fff; }
  .sheet { margin: 0; max-width: none; box-shadow: none; }
  .step, .diagram, .call, table, pre { break-inside: avoid; }
  h2, h3 { break-after: avoid; }
}
```

Responsive CSS:
- At narrow widths, remove the outer page margin and reduce hero/content padding.
- Allow workflow nodes to wrap.
- Ensure tables and long code/expressions wrap instead of overflowing.

## Delivery checklist
Before sharing the file, verify:
- [ ] HTML is complete and valid enough to open directly in a browser.
- [ ] All CSS is embedded; no external assets are required.
- [ ] Main steps are numbered and ordered.
- [ ] Settings tables show exact values and expressions.
- [ ] Code blocks are complete and copyable.
- [ ] Workflow diagram matches the written steps.
- [ ] No credentials or secrets are exposed.
- [ ] A4 print styles are included.
- [ ] The file exists at the exact path linked in the response.
- [ ] The response briefly describes the file and provides the download link.

## Default response when using this skill
Create the HTML directly rather than asking the user to approve a draft first. Keep the chat response short: say the file is ready, mention any important assumptions, and provide the download link.
