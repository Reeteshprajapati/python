
import time
import sys
import random
from colorama import Fore, Style, init

init(autoreset=True)

lyrics = [
    ("Kaay zid kar rahi kaay ko mar rahi...", 0.5),
    ("Kaay zid kar rahi kaay ko mar rahi aise var ke laane...", 0.8),
    # ("Kaay zid kar rahi kaay ko mar rahi aise var ke laane", 1.5),

    ("Jaake sees pe ganga aur gale mein daare phir rahe saanp...", 0.8),
    ("Jaake sees pe ganga aur gale mein daare phir rahe saanp...", 1.5),

    ("Itne seedhe-saadhe hain sab kehte bholenath bholenath...", 0.8),
    ("Jaake sees pe ganga aur gale mein daare phir rahe saanp...", 0.8),
    ("Itne seedhe-saadhe hain sab kehte bholenath bholenath...", 1.5),

    ("Na khapra na chhapra na foos ki dhare madhiya...", 0.8),
    ("Ka khave ko dharo wahaan bas rovat rahat ladiya...", 0.8),
    ("Na khapra na chhapra na foos ki dhare madhiya...", 0.8),
    ("Ka khave ko dharo wahaan bas rovat rahat ladiya...", 2.0),
]

colors = [
    Fore.CYAN,
    Fore.MAGENTA,
    Fore.YELLOW,
    Fore.GREEN,
    Fore.LIGHTCYAN_EX,
    Fore.LIGHTMAGENTA_EX,
]

char_delay = 0.045  # Time between characters

print(Fore.LIGHTWHITE_EX + Style.BRIGHT)
print("=" * 55)
print("          🎵  LYRICS PLAYER  🎵")
print("=" * 55)
time.sleep(1)

try:
    for line, pause in lyrics:
        color = random.choice(colors)

        # Typewriter effect
        for char in line:
            sys.stdout.write(color + Style.BRIGHT + char)
            sys.stdout.flush()
            time.sleep(char_delay)

        print()  # Move to next line
        time.sleep(pause)

    print("\n" + Fore.LIGHTGREEN_EX + Style.BRIGHT)
    print("             ♪ END OF SONG ♪")

except KeyboardInterrupt:
    print(Fore.RED + "\nLyrics stopped.")
