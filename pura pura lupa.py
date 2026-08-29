import os
import time
from colorama import Fore, init

init(autoreset=True)

os.system("cls")
os.system("title PURA PURA LUPA - MUSIC PLAYER")

# =========================
# MUSIC PLAYER
# =========================

print(Fore.LIGHTCYAN_EX + "╔══════════════════════════════════════════╗")
print(Fore.LIGHTCYAN_EX + "║              PURA PURA LUPA              ║")
print(Fore.LIGHTCYAN_EX + "║                  Mahen                   ║")
print(Fore.LIGHTCYAN_EX + "╚══════════════════════════════════════════╝")
print()

print(Fore.LIGHTMAGENTA_EX + "♫ Loading", end="")

for i in range(5):
    time.sleep(0.4)
    print(".", end="")

print("\n")
time.sleep(1)

# =========================
# LIRIK
# =========================

lyrics = [
    "Tiba tiba kamu datang,Saat kau telah dengan dia",
    "Semakin hancur hatikuuuuu",
    "Jangan datang lagi cinta",
    "Bagaimana aku bisa lupa",
    "Padahal kau tahu keadaannya",
    "Kau bukanlah untukkuuu!",
    "Jangan lagi rindu cinta",
    "Ku tak mau ada yang terluka",
    "Bahagiakan dia aku tak apaaaaa",
    "Biar aku yang pura pura lupaaaaa",
]

# =========================
# EFEK KETIKAN
# =========================

for line in lyrics:

    print(Fore.LIGHTCYAN_EX + "♪ ", end="")

    for huruf in line:
        print(huruf, end="", flush=True)
        time.sleep(0.08)

    print()
    time.sleep(2)

# =========================
# SELESAI
# =========================

print()
print(Fore.LIGHTGREEN_EX + "╔══════════════════════════════════════════╗")
print(Fore.LIGHTGREEN_EX + "║              SONG FINISHED               ║")
print(Fore.LIGHTGREEN_EX + "╚══════════════════════════════════════════╝")

time.sleep(1)

# =========================
# KATA-KATA GALAU
# =========================

print()
print(Fore.LIGHTMAGENTA_EX + "♡ ", end="")

kata_galau = "Kadang kita harus pura-pura lupa, meskipun hati masih berharap..."

for huruf in kata_galau:
    print(huruf, end="", flush=True)
    time.sleep(0.05)

print()
print(Fore.LIGHTMAGENTA_EX + "─────────────── ♡ ───────────────")

input("\nPress ENTER to melupakannya... (kalau bisa)")