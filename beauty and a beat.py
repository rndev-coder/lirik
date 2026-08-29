import os
import time
from colorama import Fore, init

init(autoreset=True)

os.system("cls")
os.system("title MUSIC PLAYER")

colors = [
    Fore.LIGHTCYAN_EX,
    Fore.LIGHTMAGENTA_EX,
    Fore.LIGHTGREEN_EX,
    Fore.LIGHTYELLOW_EX,
    Fore.LIGHTBLUE_EX,
]

lyrics = [
    "AYY-AYY-AYY",
    "WE GONNA PARTY LIKE IT'S 3012 TONIGHTTTTT",
    "I WANNA SHOW YOU ALL THE FINER THINGS IN LIFEEE",
    "SO JUST FORGET ABOUT THE WORLD WE YOUNG TONIGHTTTTT",
    "I'M COMING FOR YA...",
    "I'M COMING FOR YA...",
    "CAUSEE ALLLLL I NEEDDD...",
    "IS A BEAUTY AND A BEATTT",
    "WHO CAN MAKE MY LIFE COMPLETEEEEEEE..."

]

def typing(text, color):
    print(color + "♪ ", end="", flush=True)
    for c in text:
        print(c, end="", flush=True)
        time.sleep(0.08)
    print()

os.system("cls")

print(Fore.LIGHTMAGENTA_EX + """
╠══════════════════════════════════════════════╣
║  Song   : Beauty And A Beat                  ║
║  Artist : Justin Bieber                      ║
║  Player : CMD Python                         ║
╚══════════════════════════════════════════════╝
""")

for i, line in enumerate(lyrics):
    color = colors[i % len(colors)]
    typing(line, color)
    time.sleep(0.7)

print(Fore.LIGHTBLUE_EX + """

███████╗██╗███╗   ██╗██╗███████╗██╗  ██╗
██╔════╝██║████╗  ██║██║██╔════╝██║  ██║
█████╗  ██║██╔██╗ ██║██║███████╗███████║
██╔══╝  ██║██║╚██╗██║██║╚════██║██╔══██║
██║     ██║██║ ╚████║██║███████║██║  ██║
╚═╝     ╚═╝╚═╝  ╚═══╝╚═╝╚══════╝╚═╝  ╚═╝

        BY:R-DEV
""")

input("\nEnter untuk pindah planet...")