import sys
import os
from choice_language import turkish
from stopwatch import stopwatchs
import threading

print("\033[?25l", end="")

os.system("")                # Windows'ta ANSI kodlarını etkinleştirir
print("\033[2J\033[H", end="")   # ekranı temizle
print()                      # 1. satır sayaç için boş kalsın
#print("Yazınız:")            # yazı alanı 2. satırdan başlar

if sys.stdin.encoding.lower() != 'utf-8':
    try:
        sys.stdin.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

t1 = threading.Thread(target=turkish, daemon=True)
t2 = threading.Thread(target=stopwatchs, daemon=True)
t1.start()
t2.start()

try:
    t1.join()
    t2.join()
except KeyboardInterrupt:
    pass