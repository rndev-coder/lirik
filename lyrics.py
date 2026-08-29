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
│ 🎵 Lagu  : beauty and a beat │
│ 💿 Coding : VS Code          │
│ 🎧 Player : CMD              │
╰──────────────────────────────╯
""" + Style.RESET_ALL)


progress()


# GANTI ISI INI DENGAN LIRIK/TULISAN KAMU
lyrics = [
    "ayy-ayy-ayy",
    "We gonna party like it's 3012 tonightttt",
    "I wanna show you all the finer things in life",
    "so just forget about the world, we young tonight",
    "I'm coming for ya, I'm coming for ya",
    "Cause allll I need",
    "is a beauty and a beat",
    "Who can make my life complete"
]


# MAIN PLAYER
for i, baris in enumerate(lyrics):

    os.system("cls")

    print(judul + """
╔══════════════════════════════════╗
║       🌌 beauty and a beat       ║
║             🎧 PLAY              ║
╚══════════════════════════════════╝
""" + Style.RESET_ALL)

    print()

    warna_sekarang = warna[i % len(warna)]

    print(Fore.LIGHTWHITE_EX + f"♪ Track {i+1:02d}\n")

    print(warna_sekarang, end="")
    ketik(baris, 0.08)

    print(Style.RESET_ALL)

    time.sleep(1)


# END
os.system("cls")

print(selesai + """
╔══════════════════════════════════╗
║                                  ║
║            FINISHHHH             ║
║                                  ║
╚══════════════════════════════════╝
""" + Style.RESET_ALL)


input("\nTekan Enter untuk keluar...")