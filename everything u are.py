import os
import time
from colorama import Fore, init

init(autoreset=True)

os.system("cls")
os.system("title EVERYTHING U ARE - MUSIC PLAYER")

# =========================
# MUSIC PLAYER
# =========================

print(Fore.LIGHTCYAN_EX + "╔══════════════════════════════════════════╗")
print(Fore.LIGHTCYAN_EX + "║             EVERYTHING U ARE             ║")
print(Fore.LIGHTCYAN_EX + "║                  Hindia                  ║")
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
    "Kita saling bantu melepas perasaan",
    "Tinggi ke angkasa menantang dunia",
    "Merayakan muda tuk satu jam saja",
    "Kita hampir mati dan kau selamatkan aku",
    "Dan ku menyelamatkanmu dan sekarang aku tahu",
    "Cerita kita tak jauh berbeda",
    "Got beat down by the world sometimes I wanna fold",
    "Namun suratmu kan ku ceritakan ke anak-anakku nanti",
    "Bahwa aku pernah dicintai with everything u are",
    "Fully as I am with everything u are....",
]

# =========================
# EFEK KETIKAN
# =========================

for line in lyrics:

    print(Fore.LIGHTCYAN_EX + "♪ ", end="")

    for huruf in line:
        print(huruf, end="", flush=True)
        time.sleep(0.05)

    print()
    time.sleep(1)

# =========================
# SELESAI
# =========================

print()
print(Fore.LIGHTGREEN_EX + "╔══════════════════════════════════════════╗")
print(Fore.LIGHTGREEN_EX + "║              SONG FINISHED               ║")
print(Fore.LIGHTGREEN_EX + "╚══════════════════════════════════════════╝")
