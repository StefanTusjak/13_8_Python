# Otevřeme soubor 'data.txt' v režimu 'r+'
# 'r+' = čtení i zápis (soubor musí existovat!)
f = open("data.txt", "r+", encoding="utf-8")

# Posuneme kurzor na 25. znak od začátku souboru
# Další operace budou pracovat od této pozice
f.seek(25)

# Ořízneme (zkrátíme) soubor od aktuální pozice kurzoru
# Znamená to, že vše ZA 25. znakem bude odstraněno
f.truncate()

# Uzavření souboru – důležité pro zápis změn a uvolnění prostředků
f.close()
