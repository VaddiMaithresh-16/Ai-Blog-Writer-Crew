# AI Blog Writing Crew

Single-file CrewAI project. 3 AI agents plan, write, edit blog post from one topic, using Gemini.

Agents: Content Strategist -> Blog Writer -> Editor. Sequential process. Output saved as markdown.

## Requirements

- Python 3.10+
- Gemini API key (free) — get from [Google AI Studio](https://aistudio.google.com/apikey)

## Download

**Option A — Git**
```bash
git clone https://github.com/MaithreshVaddi-27/Ai-Blog-Writer-Crew.git
cd Ai-Blog-Writer-Crew
```

**Option B — ZIP**
Download ZIP, extract, open terminal in extracted folder.

## Setup — macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```
Open `.env`, paste your key:
```
GEMINI_API_KEY=your_actual_key_here
```

## Setup — Windows

PowerShell:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```
CMD:
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
pip install -r requirements.txt
copy .env.example .env
```
Open `.env` in notepad, paste your key:
```
GEMINI_API_KEY=your_actual_key_here
```

If PowerShell blocks activation script, run once:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

## Usage

Pass topic as flag:
```bash
python crew.py --topic "Why every developer should learn prompt engineering in 2026"
```

Or run without flag, get prompted:
```bash
python crew.py
```

Custom output path:
```bash
python crew.py --topic "Intro to Vector Databases" -o output/vector-db.md
```

Override model (default `gemini/gemini-2.5-flash`, or set `MODEL_NAME` in `.env`):
```bash
python crew.py --topic "Serverless in 2026" --model gemini/gemini-2.5-pro
```

Each run writes to `output/<topic-slug>-<timestamp>.md` unless `-o` given, so past runs never get overwritten.

## Project structure

```
Ai-Blog-Writer-Crew/
├── crew.py           # agents, tasks, crew, CLI
├── requirements.txt
├── .env.example
├── .env              # your key, git-ignored, never commit
├── output/           # generated posts land here
├── README.md
└── LICENSE
```

## Troubleshooting

| Problem | Fix |
|---|---|
| `Missing GEMINI_API_KEY` | Check `.env` exists, has real key, no quotes needed |
| `ModuleNotFoundError: crewai` | venv not activated, or `pip install -r requirements.txt` not run |
| PowerShell activation blocked | run `Set-ExecutionPolicy` command above |
| Rate limit / 429 error | Gemini free tier has request limits, wait or switch model in `.env` |
| Garbled/empty output | model overloaded, rerun, or switch `MODEL_NAME` to `gemini/gemini-2.5-flash-lite` |

## Security note

`.env` holds real secret, gitignored already. Never zip, commit, or share it. If a key ever leaks (posted, committed, zipped and sent somewhere), revoke it immediately in Google AI Studio and issue new one.

## License

MIT — see [LICENSE](LICENSE).
