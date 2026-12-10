import speech_recognition as sr
import os
import time
import subprocess
import shutil
import pygame

# Initialize pygame mixer for audio playback
pygame.mixer.init()

def speak(text):
    print(f"Jarvis: {text}")
    try:
        temp_file = "temp_voice.mp3"
        # tr-TR-AhmetNeural (Çok profesyonel, yapay zeka podcast/anlatıcı erkek sesi)
        # edge-tts CLI aracı PATH'ten ya da venv içinden çağrılıyor
        edge_cmd = shutil.which("edge-tts") or os.path.join("venv", "Scripts", "edge-tts")
        subprocess.run([
            edge_cmd,
            "--voice", "tr-TR-AhmetNeural",
            "--rate", "+10%",
            "--text", text,
            "--write-media", temp_file
        ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Sesi çal
        pygame.mixer.music.load(temp_file)
        pygame.mixer.music.play()
        
        # Ses bitene kadar bekle
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
            
        pygame.mixer.music.unload()
        # Geçici dosyayı sil
        try:
            os.remove(temp_file)
        except OSError:
            pass
    except Exception as e:
        print("Ses oynatma hatası:", e)

def listen(prompt=None):
    if prompt:
        speak(prompt)
    
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Dinleniyor...")
        # Ortam gürültüsünü engellemek için hafif bir kalibrasyon
        r.adjust_for_ambient_noise(source, duration=0.5)
        # Dinamik gürültü kesmeyi bazen manuel sınırlandırmak yardımcı olur
        r.energy_threshold = max(300, r.energy_threshold)
        audio = r.listen(source)
        
    try:
        print("Anlaşılıyor...")
        text = r.recognize_google(audio, language="tr-TR")
        print(f"Sen: {text}")
        return text.lower()
    except sr.UnknownValueError:
        print("Ses anlaşılamadı.")
        return ""
    except sr.RequestError as e:
        print(f"Google API hatası; {e}")
        return ""
