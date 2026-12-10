# Anthropic 89

[![Anthropic 89 · Agent Auditing](guia/assets/banner-en.jpg)](https://inematds.github.io/anthropic-89/guia/en/)

[English guide](https://inematds.github.io/anthropic-89/guia/en/) · [Português](README.md) · [English](README.en.md) · [Español](README.es.md) · [Playbook (in Portuguese)](PLAYBOOK.md)

## What it is

An independent toolkit from INEMA for finding rules that make agents do the same work twice. It builds on an Anthropic experiment in which requiring a second model to check every call increased the cost per ticket by 89% while observed accuracy stayed the same. The toolkit shows you how to audit your own setup, preserve controls, and test one change at a time.

- [Tips, sources, and audit prompt (in Portuguese)](DICAS.md)
- [Read-only audit of the INEMA environment (in Portuguese)](AUDITORIA.md)
- [Blank spreadsheet](kit/comparacao.csv) and [synthetic example](exemplos/comparacao.csv)
- [Anthropic article from December 8, 2026](https://claude.dev/blog/unhobbling-agent-harnesses/)

## Technical setup

Use Python 3.9 or later. Run these commands from the repository directory to verify the toolkit:

```bash
python3 kit/auditar.py exemplos/CLAUDE.md
python3 kit/comparar.py exemplos/comparacao.csv
```

The first command lists file sizes, hashes, and candidate lines. The second validates the A/B pairs and calculates the change in usage per accepted deliverable. The example data is synthetic. To audit your own environment, pass only the instruction files you have selected. The scripts run locally using the Python standard library. The inventory includes file paths in its output, so summarize the results before sharing them.

## The process from start to finish

1. 🧠 Choose a task whose outcome you can verify and write down the acceptance criterion.
2. ⚙️ Run `python3 kit/auditar.py arquivo.md` and review the flagged lines. Use the audit prompt in `DICAS.md` to investigate your hypotheses.
3. 🧠 If available in your Claude Code version, use `/doctor prompt-audit caminho/do/projeto` to audit the instructions. If you maintain an agent on the Claude Platform, consult `/claude-api prompt-audit` and `/claude-api harness-audit` to review the prompts and implementation. Work in read-only mode until you decide what to test.
4. 🧠 Create version B in a copy. Run the same inputs with the same model under the same conditions, alternating the order of A and B. Record failures as well.
5. ⚙️ Fill in `kit/comparacao.csv` and run `python3 kit/comparar.py kit/comparacao.csv`. Compare the measured metric, elapsed time, number of calls, and acceptance results.

🎬 A demo video is in production for lives4.