import requests
import time
from bs4 import BeautifulSoup

# ==============================
# MASUKKAN TOKEN & CHAT ID KAMU
BOT_TOKEN = "8369295894:AAGkIGaB1Sr3T18AcRgb9oulDCuvR06pCpM"
CHAT_ID = "1700628112"
# ==============================

KEYWORDS = ["akuisisi", "pengambilalihan", "takeover"]

def send_message(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

def check_cnbc():
    url = "https://www.cnbcindonesia.com/market"
    r = requests.get(url, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    for a in soup.select("a"):
        title = (a.text or "").lower()
        link = a.get("href") or ""

        if any(kw in title for kw in KEYWORDS):
            send_message(f"🔥 [CNBC] Deteksi akuisisi!\n\n{a.text}\n{link}")
            print("CNBC Alert:", a.text)
            time.sleep(2)

def check_kontan():
    url = "https://investasi.kontan.co.id/news/saham"
    r = requests.get(url, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    for a in soup.select("a"):
        title = (a.text or "").lower()
        link = a.get("href") or ""

        if any(kw in title for kw in KEYWORDS):
            send_message(f"🔥 [KONTAN] Deteksi akuisisi!\n\n{a.text}\n{link}")
            print("KONTAN Alert:", a.text)
            time.sleep(2)

def check_idx():
    url = "https://www.idx.co.id/beranda/pengumuman/"
    r = requests.get(url, timeout=10)
    soup = BeautifulSoup(r.text, "html.parser")

    for a in soup.select("a"):
        title = (a.text or "").lower()
        link = a.get("href") or ""

        if any(kw in title for kw in KEYWORDS):
            send_message(f"🔥 [IDX] Deteksi akuisisi!\n\n{a.text}\n{link}")
            print("IDX Alert:", a.text)
            time.sleep(2)

# ==============================
# MAIN LOOP
# ==============================
if __name__ == "__main__":
    send_message("🔔 Bot Multi-Alert Akuisisi BERJALAN...")

    while True:
        try:
            print("Cek berita...")
            check_cnbc()
            check_kontan()
            check_idx()
        except Exception as e:
            print("Error:", e)

        time.sleep(30)  # cek setiap 30 detik
