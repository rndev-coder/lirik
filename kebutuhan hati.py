import os
import time
from colorama import Fore, Style, init

init(autoreset=True)

os.system("title MUSIC PLAYER")

print(Style.BRIGHT + Fore.LIGHTCYAN_EX + "Bentar oi sabarrrrrrrr")
input(Style.BRIGHT + Fore.LIGHTCYAN_EX + "Tekan Enter untuk memulai...")

os.system("cls")

lyrics = [
    "Bila tak menyatu, mengapa harus dirimu????",
    "Dan sekarang engkau telah pergi, lenyaplah semua tentangmu",
    "Hati berbisik lirih, mengharapmu untuk kembaliiiiii",
    "Ku paham, kamu takkan bisa",
    "Kan kusimpan segala angan",
    "Teruslah kau berlari...",
    "Aku tak akan menahan lagi...",
    "Uh-oh, biar kuabaikan",
    "Kebutuhan hati ini, Kasih..."
]

def typing(text):
    print(Style.BRIGHT + Fore.LIGHTWHITE_EX + "♪ ", end="", flush=True)
    for c in text:
        print(Style.BRIGHT + Fore.LIGHTWHITE_EX + c, end="", flush=True)
        time.sleep(0.18)
    print()

for line in lyrics:
    os.system("cls")

    print(Style.BRIGHT + Fore.LIGHTCYAN_EX + """
╔══════════════════════════════════════════════╗
║               MUSIC PLAYER                   ║
╠══════════════════════════════════════════════╣
║  Song   : Kebutuhan Hati                     ║
║  Artist : Kaleb J                            ║
║  Player : CMD Python                         ║
╚══════════════════════════════════════════════╝
""")

    typing(line)
    time.sleep(1.5)

print(Style.BRIGHT + Fore.LIGHTBLUE_EX + """

███████╗██╗███╗   ██╗██╗███████╗██╗  ██╗
██╔════╝██║████╗  ██║██║██╔════╝██║  ██║
█████╗  ██║██╔██╗ ██║██║███████╗███████║
██╔══╝  ██║██║╚██╗██║██║╚════██║██╔══██║
██║     ██║██║ ╚████║██║███████║██║  ██║
╚═╝     ╚═╝╚═╝  ╚═══╝╚═╝╚══════╝╚═╝  ╚═╝

               BY : R-DEV_404
""")

input(Style.BRIGHT + Fore.LIGHTGREEN_EX + "\nTekan Enter Untuk Melupakannya Awkwk Any...")