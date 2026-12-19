# Auto Notes to Sheets

A React and TypeScript app built for SBUHacks 2025. It turns sales and support transcripts into summaries, next steps and CSV exports.

## Run the offline checks

From the repository root, use Node.js 22.16 and Python 3.9 or newer. No API credentials or npm packages are needed for these checks.

```sh
python3 evaluate.py
```

Expected result is **6/6 regression checks passed**. The script runs the app’s TypeScript sentiment function on [six synthetic calls](data/calls.csv). Each row contains an `id` (string), `transcript` (fictional text) and `expected` (Positive, Neutral or Negative). The labels record expected software behavior. They do not measure accuracy against human judgments.

[Open the annotated notebook](notebooks/sentiment.ipynb) to see why “There is no problem” gets a negative label.

## Run the web app

```sh
npm ci
npm run dev
```

Open the URL printed by Vite. Paste a transcript from the CSV into the upload form to try the text workflow. The CSV is a test fixture for the evaluator. Run `npm run build` to type-check and build the app.

## How analysis works

The local fallback uses keyword rules. Optional integrations use AssemblyAI for audio transcription and a hosted NeuralSeek agent for call analysis. This repository has no model training step. The offline checks cover only the local sentiment rules.

Keep real credentials out of browser code and version control. Vite exposes `VITE_*` values to the browser. Use a server-side integration for private keys before deployment.

## Project structure

```
data/             // synthetic transcripts
notebooks/        // sentiment walkthrough
evaluate.py       // offline regression checks
src/
  components/     // layout + reusable UI
  context/        // calls + sheet state management
  data/           // seeded mock calls
  pages/          // route-level screens
  types/          // shared TypeScript contracts
  utils/          // transcript parser, CSV export, formatters
```

## Notes

- CSV exports run fully in the browser using the current in-memory dataset.
- `CallsContext` simulates AI + Google Sheets responses so the UI feels production-ready even without APIs.

### Financial health analysis

Use `/financial` to paste balance, income, and cash flow statements. When `VITE_NEURALSEEK_FIN_AGENT` is set, the UI calls the `Financial_Health_Agent` and surfaces the score, strengths, risks, and recommended actions. Without the env var the page stays visible but reminds you to configure the agent.
