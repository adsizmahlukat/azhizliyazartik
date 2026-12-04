import sys
import time

def stopwatchs():
    for saniye in range(60, -1, -1):
        sys.stdout.write(f"\0337\033[1;1H\033[2KKalan Süre: {saniye:02d} saniye\0338")
        sys.stdout.flush()
        time.sleep(1)
    sys.stdout.write("\0337\033[1;1H\033[2KSüre doldu\0338")
    sys.stdout.flush()