import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
    model = genai.GenerativeModel('gemini-2.5-flash')
    chat_session = model.start_chat(history=[])
else:
    model = None
    chat_session = None
    print("UYARI: .env dosyasında GEMINI_API_KEY bulunamadı. Yapay zeka cevapları çalışmayacak!")

def ask_gemini(prompt):
    if not chat_session:
        return "Üzgünüm, API anahtarım olmadığı için bu soruya cevap veremiyorum."
    
    try:
        # Daha kısa ve sohbet havasında bir cevap istiyoruz
        response = chat_session.send_message("Lütfen aşağıdaki soruya veya ifadeye çok kısa, öz ve asistan gibi (Jarvis stilinde) cevap ver:\n" + prompt)
        return response.text.strip()
    except Exception as e:
        print(f"Gemini API Hatası: {e}")
        return "Bağlantımda bir sorun var efendim, cevap alamıyorum."
