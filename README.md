# 🎤 Voice Translator AI Assistant

Simple real-time AI assistant that listens to microphone input, transcribes speech to text, and translates it into a target language.

---

## 🚀 Features

- 🎤 Microphone input recording
- 🧠 Speech-to-text using Whisper model
- 🌐 Real-time translation
- 🖥 Console output of original and translated text

---

## 🧠 How it works
Microphone → Energy detection → Phrase buffering → Whisper STT → Translation
---

## ⚙️ Tech Stack

- Python 3.9+
- faster-whisper (speech recognition)
- deep-translator (translation)
- sounddevice (audio input)
- numpy (audio processing)

---

## 📦 Installation

```bash
python3 -m pip install sounddevice numpy faster-whisper deep-translator
source .venv/bin/activate
python run.py