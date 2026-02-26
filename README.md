# langchain-gemini-app

A small starter project that demonstrates using LangChain with Google's GenAI integration.

This repository contains a minimal app scaffold and notes for getting started on macOS. It includes instructions to create a Python virtual environment, install required packages (including `langchain-google-genai` and `Pillow`), and run a simple import/verification step.

## Prerequisites

- macOS (instructions assume zsh)
- Python 3.8+ available as `python3` (install via Homebrew if needed)
- Homebrew (optional, for native libraries used by Pillow)

## Quick start

1. Clone the repo (if you haven't already):

   git clone <your-repo-url>
   cd langchain-gemini-app

2. Create and activate a virtual environment (recommended name: `.venv`):

```bash
python3 -m venv .venv
source .venv/bin/activate
```

3. Upgrade pip and install the main dependencies:

```bash
python -m pip install --upgrade pip
pip install langchain-google-genai Pillow
```

4. Verify the installation:

```bash
pip show langchain-google-genai Pillow

# quick import check (note: Pillow's import name is `PIL`)
python -c "import importlib; print('Pillow:', importlib.util.find_spec('PIL') is not None); print('langchain-google-genai:', importlib.util.find_spec('langchain_google_genai') is not None)"
```

If the `langchain_google_genai` import check returns `False`, consult `pip show langchain-google-genai` to find the installed package metadata and the correct import name (some packages use a different import path than the pip package name).

5. Save installed packages to `requirements.txt` (optional but recommended):

```bash
pip freeze > requirements.txt
```

6. When finished working, deactivate the environment:

```bash
deactivate
```

## Troubleshooting Pillow on macOS

Pillow normally installs binary wheels. If pip attempts to build Pillow from source and fails, install the native libraries with Homebrew and reinstall:

```bash
brew install libjpeg zlib libtiff openjpeg webp little-cms2 pkg-config
pip install --no-cache-dir --force-reinstall Pillow
```

## Environment variables

Place runtime secrets and API keys in a `.env` file in the project root (do not commit `.env`). Example `.env` entries:

```env
# .env example
GOOGLE_API_KEY=your_api_key_here
OTHER_SECRET=...
```

Add `.env` to `.gitignore` if present, and also ignore your virtual environment:

```bash
echo ".venv/" >> .gitignore
echo ".env" >> .gitignore
```

## VS Code

In VS Code, select the interpreter at `./.venv/bin/python` via `Python: Select Interpreter` so the editor uses your venv.

## Example usage (very small test)

Create a file `tests/check_imports.py` with:

```python
from PIL import Image
print('Pillow OK')

try:
	import langchain_google_genai
	print('langchain-google-genai import OK (langchain_google_genai)')
except Exception:
	# import path may differ; check `pip show langchain-google-genai`
	print('langchain-google-genai import failed; check package docs or `pip show` for import name')
```

Run it with:

```bash
python tests/check_imports.py
```

## Alternatives and next steps

- Use `pyenv` to manage Python versions if you need multiple interpreters.
- For dependency & packaging management consider `poetry` or `pipenv`.
- Add a LICENSE file and more detailed usage examples as you build features.

## Contributing

Feel free to open issues or PRs with improvements, examples, or bug fixes.

## License

This project does not include a license file by default. Add a `LICENSE` (for example, MIT) if you want to make the repo open-source.

