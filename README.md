# OMEGA AI za GitHub

> **Autonomously evolving AI agent that continuously improves GitHub repositories to the maximum.**

[![CI](https://github.com/spaja86/OMEGA-AI-za-GIT-HUB/actions/workflows/ci.yml/badge.svg)](https://github.com/spaja86/OMEGA-AI-za-GIT-HUB/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## What is OMEGA AI?

OMEGA AI is an intelligent GitHub automation engine that inspects any repository, identifies areas for improvement, and applies targeted fixes — all automatically. It runs in an infinite evolving improvement loop:

```
┌─────────────────────────────────────────────┐
│  OMEGA AI  Improvement Loop                 │
│                                             │
│  Analyze → Find → Improve → Repeat ♾       │
└─────────────────────────────────────────────┘
```

**What it improves:**

| Category            | Examples                                       |
|---------------------|------------------------------------------------|
| 📄 Documentation    | README, CONTRIBUTING guide, missing sections   |
| 🔒 Security         | Dependabot, CodeQL, SECURITY.md                |
| ⚙️ CI/CD            | GitHub Actions workflows                       |
| 🏥 Repository health| Description, topics, branch protection        |

---

## Installation

```bash
# Clone the repository
git clone https://github.com/spaja86/OMEGA-AI-za-GIT-HUB.git
cd OMEGA-AI-za-GIT-HUB

# Install (requires Python 3.10+)
pip install -e .
```

---

## Usage

### Analyze a repository (read-only)

```bash
export GITHUB_TOKEN=ghp_your_token

omega-ai analyze --repo owner/your-repo
```

### Run the full improvement engine

```bash
# Dry run – analyze only, no changes committed
omega-ai run --repo owner/your-repo --dry-run

# Live run – applies all improvements automatically
omega-ai run --repo owner/your-repo

# Control the number of improvement cycles (default: 10)
omega-ai run --repo owner/your-repo --cycles 5
```

### Run via GitHub Actions

The included workflow at `.github/workflows/omega_ai.yml` runs OMEGA AI:

- **Automatically** every Monday at 06:00 UTC
- **On demand** via `Actions → OMEGA AI → Run workflow`

---

## How it works

```
OmegaEngine
    └── ImprovementAgent (per cycle)
            ├── Analyzers
            │     ├── DocumentationAnalyzer
            │     ├── RepositoryHealthAnalyzer
            │     └── SecurityAnalyzer
            └── Improvers
                  ├── DocumentationImprover
                  ├── SecurityImprover
                  └── CICDImprover
```

1. **Analyzers** inspect the repository via the GitHub API and produce `Finding` objects.
2. **Improvers** receive those findings and commit the necessary files.
3. The engine repeats until no further improvements are possible or the cycle limit is reached.

---

## Development

```bash
pip install -r requirements-dev.txt

# Run tests
pytest

# Lint
flake8 omega_ai tests --max-line-length=100

# Format
black omega_ai tests
```

---

## Contributing

Pull requests are welcome! Please see [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

---

## License

[MIT](LICENSE)
