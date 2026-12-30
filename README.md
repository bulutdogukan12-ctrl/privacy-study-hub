# CIPP/E Study
Current question bank v4.1 uses separate cases for each mock. Rebuild extensions with `python3 scripts/expand.py` followed by `python3 scripts/validate_content.py`. Earlier generators overwrite the bank.


A personal, English-language preparation app: 36 short lessons, 370 original practice questions, two separate 90-question mock forms, 180 recall cards and a 30-question diagnostic. The AIGP starter module includes 13 lessons with separate case scores. See [item review](research/Set-A.md). React, TypeScript and Vite; progress stays in IndexedDB in your browser.

## Run locally

With Node.js 22+ and pnpm installed:

```sh
pnpm install
pnpm dev --port 5186
```

Open http://127.0.0.1:5186. On this Mac, double-click `Start CIPP Study.command` to use the installed runtime. Keep the terminal running. Use the same browser and port to retain the same local progress. Export a JSON backup in Settings before clearing browser data or moving devices.

```sh
pnpm build
pnpm test
python3 scripts/validate_content.py
```

Build output is `dist/`. No account, backend or AI API is needed. The interface works locally; external reference pages and optional Google Fonts require internet. The font stack falls back when offline. Deployment is outside this project's scope.

## Sources and limits

Read `research/RESEARCH.md`, `research/USER_DOCUMENTS.md`, `research/coverage.json` and `research/validation.json`. The baseline is IAPP BoK v1.3.3, effective 1 September 2025: 18 competencies and 63 mapped indicator rows. Research is bounded and transparent about reading depth, publication-page checks and national-law gaps. It does not claim an exhaustive internet or textbook review.

Your four supplied PDFs are private copies in `.private/documents/`, excluded from Git and production build output. Vite serves only those four named PDFs under `/personal/` for personal local reading. Textbook links use PDF-viewer page numbers. The 2023 textbook and 2022 practice exam are historical sources; current law and the current handbook take precedence. No official paid questions were copied into the app.

The original question bank has structural and logic validation, but has not been psychometrically calibrated or independently reviewed by a CIPP/E instructor. Mock forms revisit concepts from the teaching bank using different prompts; they are not claims to reproduce IAPP question difficulty. All 90 items are scored for practice, and percentages are not official scaled scores.

## Progress and timing

The diagnostic uses 30 practice-bank questions. Multiple selection requires an exact match. Each mock contains two 45-question halves, each 75 minutes, separated by an optional 15-minute break. Submitted halves lock permanently. Deadlines persist across reloads and continue while the app is closed. Recall intervals are 1, 3, 7, 14 and 30 days; missed recall resets to one day.

Backups are validated before replacement. Attempts preserve question version, prompt, selected answers and explanation. A running mock retains its question snapshot across content updates. Existing historical IDs are retained.

## Content maintenance

Versioned content is in `src/data/content.json`; stable IDs connect sources, competencies, lessons, questions and cards. `scripts/content.py` regenerates original teaching content and preserves existing textbook reading links. `scripts/research.py` is the initial research authoring script: do not rerun it without merging the later personal-source supplement and review metadata. Run content validation after edits.

Browser QA uses Playwright and the installed Chrome; `scripts/browser-qa.cjs` is configured for this Mac. Screenshots and QA results are in `artifacts/` (not committed).
