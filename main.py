import time
from speech_engine import listen, speak
from command_handler import process_command

def main():
    speak("Sistemler başlatıldı. Uyku modundayım. Beni uyandırmak için Jarvis demeniz yeterli.")
    print("--- JARVIS UYKU MODUNDA ---")
    
    in_conversation = False
    
    while True:
        text = listen()
        if not text:
            time.sleep(0.5)
            continue
            
        if in_conversation:
            # Sohbetteysek cümlenin içinde "kapan", "teşekkürler", "sağol", "sus" varsa çıkalım.
            if any(word in text for word in ["teşekkür", "sağol", "kapan", "sus", "yeter", "görüşürüz"]):
                speak("Rica ederim efendim, beklemeye geçiyorum.")
                in_conversation = False
                continue

            # Jarvis demesine gerek yok, direkt komutu işle
            print(f"Sohbet: {text}")
            status = process_command(text)
            if status == "EXIT":
                break
            # Eğer komut işlemi (örn. youtube açma) bittiyse sohbette kalmayabilir, ancak "CHAT" dönerse kalır
            if status != "CONTINUE":
                in_conversation = False
        else:
            if "jarvis" in text:
                command = text.replace("jarvis", "").strip()

                if "güç ver" in command:
                    speak("Sistemler devrede efendim. Ağ bağlantıları normal, bütün donanım aktif.")
                    in_conversation = True
                    continue
                
                if command == "":
                    speak("Buyrun efendim, dinliyorum...")
                    command = listen()
                
                if command:
                    print(f"Alınan Emir: {command}")
                    status = process_command(command)
                    if status == "EXIT":
                        break
                    # Eğer işlem sonrası karşılıklı sohbete gireceksek (Gemini vs.)
                    if status == "CONTINUE":
                        in_conversation = True
        
        time.sleep(0.1)

if __name__ == "__main__":
    main()
