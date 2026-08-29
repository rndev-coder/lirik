import os
import time
from colorama import Fore, init

init(autoreset=True)

os.system("cls")
os.system("title SEPARUH AKU - MUSIC PLAYER")

# =========================
# WARNA
# =========================

biru = Fore.LIGHTBLUE_EX
putih = Fore.LIGHTWHITE_EX


# =========================
# MUSIC PLAYER
# =========================

print()
print(biru + "        ╭────────────────────────────╮")
print(biru + "        │          SEPARUH AKU       │")
print(biru + "        │             NOAH           │")
print(biru + "        ╰────────────────────────────╯")
print()

print(biru + "             ♫  Loading", end="")

for i in range(6):
    time.sleep(0.35)
    print("•", end="", flush=True)

print()
time.sleep(1)


# =========================
# LIRIK
# =========================

lyrics = [
    "KARNA SAMPAI HARI INI AKU GAPERNAHH NYESEL KENAL SAMA KAMUUU...",
    "hoo-ohh",
    "dengarrr larakuuu",
    "suaraaa hatii ini memanggil namamuu",
    "kar'na separuhhh aku",
    "menyentuhh laramuu",
    "semuaaa lukamu t'lah menjadii lirihkuuu",
    "kar'na separuhh akuu",
    "dirimuuuu",
]


# =========================
# EFEK KETIKAN
# =========================

print()
print(biru + "        ─────────────────────────")
print()

for line in lyrics:

    print(biru + "          ♪ ", end="")

    for huruf in line:
        print(putih + huruf, end="", flush=True)
        time.sleep(0.18)

    print()
    time.sleep(0.3)


# =========================
# SELESAI
# =========================

print()
print(biru + "        ─────────────────────────")
print()

print(biru + "        ╭────────────────────────╮")
print(biru + "        │       ♫ FINISHED ♫     │")
print(biru + "        ╰────────────────────────╯")

print()