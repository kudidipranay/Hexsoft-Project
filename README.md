# Voice Assistant Project

A simple Python-based voice assistant that listens for voice commands and performs tasks like:

- telling the current time and date
- searching Wikipedia
- opening popular websites
- telling jokes
- launching Notepad

## Setup

1. Create a virtual environment (optional):
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```
2. Install dependencies:
   ```bash
   python -m pip install -r requirements.txt
   ```

## Running

```bash
python voice_assistant.py
```

## Notes

- `speech_recognition` uses an online speech-to-text service, so an internet connection is required for voice input.
- `pyttsx3` handles local text-to-speech output.
- If `PyAudio` is not installed or your microphone is unavailable, the assistant will fall back to typed commands.
- On Windows, `PyAudio` can be installed using a prebuilt wheel manager:
  ```bash
  python -m pip install pipwin
  pipwin install pyaudio
  ```
