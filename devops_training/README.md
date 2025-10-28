# devops_training (new)

Simple Python project with GitHub Actions:
- `pytest` for tests
- a demo script `src/app/hello.py`
- CI runs tests and then runs the script

## Local setup
```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python src/app/hello.py


---

# B) Make sure Python works locally

1) **Create a virtual environment**
```bash
python -m venv .venv
