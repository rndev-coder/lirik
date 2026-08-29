import time
import os
import random
from colorama import Fore, Style, init

init(autoreset=True)

os.system("color 0F")
os.system("cls")

# Warna neon
warna = [
    Fore.LIGHTCYAN_EX,
    Fore.LIGHTMAGENTA_EX,
    Fore.LIGHTGREEN_EX,
    Fore.LIGHTYELLOW_EX,
    Fore.LIGHTWHITE_EX
]

judul = Fore.LIGHTMAGENTA_EX
info = Fore.LIGHTCYAN_EX
selesai = Fore.LIGHTYELLOW_EX


def ketik(teks, speed=0.02):
    for huruf in teks:
        print(huruf, end="", flush=True)
        time.sleep(speed)
    print()


def progress():
    print(info + "\n🎵 Loading lagu...")

    for i in range(31):
        bar = "█" * i + "░" * (30 - i)
        persen = i * 3
        print(f"\r[{bar}] {persen}%", end="", flush=True)
        time.sleep(0.35)

    print("\n")


print(info + """
╭──────────────────────────────╮
│ 🎵 Lagu  :shape of my heart  │
│ 💿 Coding : VS Code          │
│ 🎧 Player : Termnal          │
╰──────────────────────────────╯
""" + Style.RESET_ALL)


progress()


# GANTI ISI INI DENGAN LIRIK/TULISAN KAMU
lyrics = [
 "I don't know where to start",
 "But to show you the shape of my heart",
 "I'm lookin' back on things I've done",
 "I never wanna play the same old part",
 "I'll keep you in the dark (keep you in the dark)",
 "Now let me show you the shape of my heart",
 "Looking back on the things I've done",
 "I was trying to be someone (trying to be someone)",
 "I played my part, kept you in the dark",
 " Now let me show you the shape of my heart",
]


# MAIN PLAYER
for i, baris in enumerate(lyrics):

    os.system("cls")

    print(judul + """
╔══════════════════════════════════╗
║       🌌 shape of my heart       ║
║             🎧 PLAY              ║
╚══════════════════════════════════╝
""" + Style.RESET_ALL)

    print()

    warna_sekarang = warna[i % len(warna)]

    print(Fore.LIGHTWHITE_EX + f"♪ Track {i+1:02d}\n")

    print(warna_sekarang, end="")
    ketik(baris, 0.15)

    print(Style.RESET_ALL)

    time.sleep(3)


# END
os.system("cls")

print(selesai + """
╔══════════════════════════════════╗
║                                  ║
║       FINISHHHH BY:R-DEV         ║
║                                  ║
╚══════════════════════════════════╝
""" + Style.RESET_ALL)

input("\nTekan Enter untuk keluar...")  