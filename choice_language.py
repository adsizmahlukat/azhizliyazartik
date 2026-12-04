import ast
import time
import random
import locale

print("Merhabalar. Basit bir geliştirici tarafından basit bir klavye hızı testine hoş geldin.")

""""
dil = input("Türkçe mi yoksa İngilizce mi test yapacaksınız?")

locale.setlocale(locale.LC_ALL, "tr_TR.UTF-8")

test = dil.lower()

"""

TIME_OUT = 60

start = time.monotonic()

with open("languages.txt", "r", encoding="utf-8") as dosya:
    icerik = dosya.read()

""""
for node in agac.body:
    if isinstance(node, ast.Assign):
        degisken_adi = node.targets[0].id
        listeler[degisken_adi] = ast.literal_eval(node.value)
"""

kelimeler = [k.strip('", \n') for k in icerik.split(",") if k.strip('", \n')]

print("\033[?25l", end="")

def turkish():

    while True:
        mevcut_kelime = random.choice(kelimeler).strip()
        print(mevcut_kelime)

        try:
            girdi = input("")
        except (EOFError, KeyboardInterrupt):
            return
        if girdi == mevcut_kelime:
            print("Correct")
        else:
            print("Incorrect")
        if time.monotonic() - start >= TIME_OUT:
            print("Süre doldu")
            break

"""def english():
    while True:"""