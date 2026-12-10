import os
import feedparser
import webbrowser
import urllib.parse
from speech_engine import speak, listen
from gemini_brain import ask_gemini

def get_news():
    speak("Hemen efendim, Habertürk'ten son gelişmeleri özetliyorum.")
    # Haberturk RSS
    rss_url = "https://www.haberturk.com/rss" # TRT Haber python botlarını engelliyor
    
    try:
        feed = feedparser.parse(rss_url)
        if not feed.entries:
            speak("Şu an haberlere ulaşamıyorum efendim.")
            return

        for i, entry in enumerate(feed.entries[:3]):
            title = entry.title
            speak(f"{i+1}. haber: {title}")
        
        speak("Gündem bu şekilde efendim.")
    except Exception as e:
        speak("Haberleri çekerken bir sorun oluştu.")

def create_folder():
    speak("Tabii efendim, klasörün adı ne olsun?")
    folder_name = listen()
    
    if folder_name:
        # Masaüstü yolunu bul
        desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
        # Güvenli isim için boşlukları alt çizgi yapalım veya aynen kullanalım
        safe_name = folder_name.replace(" ", "_").capitalize()
        new_dir = os.path.join(desktop_path, safe_name)
        
        if not os.path.exists(new_dir):
            os.makedirs(new_dir)
            speak(f"Masaüstünde {safe_name} adında bir klasör oluşturdum.")
        else:
            speak("Bu isimde bir klasör zaten var.")
    else:
        speak("Klasör adı anlaşılamadığı için işlem iptal edildi.")

def process_command(command):
    # Özel komutları kontrol et
    if "gündemden bahset" in command or "haberler" in command or "neler oluyor" in command:
        get_news()
    elif "klasör oluştur" in command or "yeni klasör" in command:
        create_folder()
    elif "güç ver" in command or "sistemleri başlat" in command:
        speak("Sistemler devrede efendim. Ağ bağlantıları normal, kameralar kapalı, mikrofon dinlemede. Size nasıl yardımcı olabilirim?")
    elif command in ["kapan", "uykuya dal", "çıkış yap", "kendini kapat"]:
        speak("Sistemler kapatılıyor. İyi günler efendim.")
        return "EXIT"
    elif "youtube" in command and "aç" in command:
        speak("Hemen YouTube'u açıyorum efendim.")
        webbrowser.open("https://www.youtube.com")
    elif "cs2" in command or ("counter" in command and "aç" in command):
        speak("Counter Strike 2 başlatılıyor efendim. Bol şans!")
        webbrowser.open("steam://rungameid/730")
    elif "spotify" in command and "aç" in command:
        # Örnek: "spotify'da tarkan aç" -> "tarkan" kelimesini ayıklayalım
        song = command.replace("spotify'da", "").replace("spotify", "").replace("aç", "").replace("şarkısını", "").strip()
        if song:
            speak(f"Spotify'da {song} için arama yapıyorum.")
            # Spotify masaüstü uygulamasında aramayı tetikler
            webbrowser.open(f"spotify:search:{urllib.parse.quote(song)}")
        else:
            speak("Spotify açılıyor efendim.")
            webbrowser.open("spotify:")
    elif "lol" in command or ("league of" in command and "aç" in command):
        speak("League of Legends istemcisi başlatılıyor efendim. İyi oyunlar!")
        try:
            os.startfile(r"C:\Riot Games\League of Legends\LeagueClient.exe")
        except FileNotFoundError:
            speak("LoL dosyası standart dizinde bulunamadı efendim.")
    elif "rainbow" in command or ("rainbow" in command and "aç" in command):
        speak("Rainbow Six Siege başlatılıyor efendim. Operasyonda başarılar!")
        webbrowser.open("steam://rungameid/359550")
    elif "vscode" in command or "visual studio code" in command or ("kodlama" in command and "aç" in command):
        speak("VS Code açılıyor efendim. İyi çalışmalar dilerim.")
        os.system("start code")
    else:
        # Eğer özel bir komut değilse Gemini'ye sor
        speak("Düşünüyorum...")
        response = ask_gemini(command)
        speak(response)
    
    return "CONTINUE"
