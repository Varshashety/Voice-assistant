Python Voice Assistant

Simple Python voice assistant demo.

What it does
- Lists available microphone devices
- Listens for speech and transcribes using Google Web Speech API
- Speaks replies using pyttsx3 (offline) or gTTS (online)

Requirements
- Python 3.8+ (virtualenv recommended)
- See `requirements.txt` for pip install list

Quick setup (Windows / PowerShell)
1. Create and activate a virtual environment (recommended):

```powershell
python -m venv venv
.
& ./venv/Scripts/Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the assistant:

```powershell
python assistant.py
```

Pushing to GitHub
- This repo is ready to push. To push to GitHub you need to authenticate. Two recommended options:

1) HTTPS with Personal Access Token (PAT)
  - Create a PAT in GitHub with "repo" scope.
  - Remove any cached GitHub credentials on Windows (Credential Manager) so you'll be prompted.
  - Then:

```powershell
git remote set-url origin https://github.com/dhana967/voice_assistant.git
git push -u origin main
```

When prompted for username use `dhana967`, and for password paste your PAT.

2) SSH (preferred long-term)
  - Generate an SSH key and add the public key to your GitHub account.
  - Then change remote and push:

```powershell
git remote set-url origin git@github.com:dhana967/voice_assistant.git
git push -u origin main
```

If you want, I can prepare additional files or help you with SSH/PAT steps.

---
Small note: The script uses the Google Web Speech API with no API key for basic demos; it may have usage limits.
