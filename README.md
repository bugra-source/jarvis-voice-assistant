# 🎙️ Jarvis — Turkish Voice Assistant (Python + Gemini)

A wake-word voice assistant that understands and speaks **Turkish**. It runs local commands (open apps, create folders, read the news) and falls back to **Google Gemini** for open-ended conversation.

Türkçe konuşan, "Jarvis" diye uyandırılan sesli asistan. Bilinen komutları kendisi çalıştırır, geri kalan her şeyi Gemini'ye sorup sesli cevap verir.

## How it works

```
 Microphone ──► SpeechRecognition (Google STT, tr-TR)
                      │
                      ▼
            Wake word "jarvis"? ──no──► keep listening (sleep mode)
                      │yes
                      ▼
              command_handler.py
        ┌─────────────┼──────────────────┐
   built-in command   │           anything else
   (news, folder,     │                  │
    YouTube, Spotify, │                  ▼
    VS Code, games)   │        gemini_brain.py (Gemini 2.5 Flash,
                      │        chat session keeps context)
                      ▼                  │
               speech_engine.py ◄────────┘
       edge-tts (tr-TR-AhmetNeural) ──► pygame playback
```

## Features

- **Wake word + conversation mode:** sleeps until it hears "Jarvis". After the first command it stays in conversation mode, so follow-ups need no wake word. Saying "teşekkürler", "sağol" or "sus" sends it back to sleep.
- **Gemini chat with memory:** uses a chat session, so it remembers earlier turns in the conversation.
- **Natural Turkish voice:** Microsoft Edge neural TTS (`tr-TR-AhmetNeural`), played with pygame.
- **News briefing:** reads the top 3 headlines from an RSS feed (`feedparser`).
- **Desktop actions:** create a folder on the desktop by voice, open YouTube, VS Code, Spotify search (`spotify:search:` URI), and launch games (Steam, League of Legends).
- **Noise handling:** ambient noise calibration and a minimum energy threshold before listening.

## Example commands

| Say | What happens |
|---|---|
| "Jarvis" → "gündemden bahset" | Reads the latest 3 headlines |
| "Jarvis yeni klasör oluştur" | Asks for a name, creates it on the desktop |
| "Jarvis spotify'da tarkan aç" | Searches Tarkan in the Spotify app |
| "Jarvis youtube aç" | Opens YouTube |
| "Jarvis kodlama aç" | Opens VS Code |
| "Jarvis güç ver" | Status report, enters conversation mode |
| Any question | Answered by Gemini, short and in "Jarvis style" |
| "kapan" | Shuts down |

## Setup (Windows)

```bash
git clone https://github.com/bugra-source/jarvis-voice-assistant.git
cd jarvis-voice-assistant
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env      # then put your Gemini API key in .env
run.bat
```

- Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com/).
- A microphone and internet connection are required (speech recognition and TTS are online).

## Project structure

```
main.py             main loop: wake word, sleep / conversation mode
command_handler.py  built-in commands, falls back to Gemini
gemini_brain.py     Gemini chat session
speech_engine.py    listen() with SpeechRecognition, speak() with edge-tts + pygame
run.bat             one-click start on Windows
```

## Tech

Python · SpeechRecognition · PyAudio · edge-tts · pygame · Google Gemini API (`google-generativeai`) · feedparser · python-dotenv

## Roadmap

- [ ] Offline wake-word detection
- [ ] Weather and calendar commands
- [ ] Move to the newer `google-genai` SDK

## Author

**Hasan Buğra Kıbık** · [LinkedIn](https://www.linkedin.com/in/hasan-bu%C4%9Fra-k%C4%B1b%C4%B1k-eng/) · [GitHub](https://github.com/bugra-source)
