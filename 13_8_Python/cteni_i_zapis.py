# Otevření souboru 'data.txt' v režimu 'r+':
# 'r+' znamená: otevřít pro čtení i zápis (read + write)
# Pokud soubor neexistuje, vyvolá chybu (na rozdíl od 'w+' nebo 'a+')
# encoding='utf-8' zajistí správné čtení/psaní i českých znaků
f = open("data.txt", "r+", encoding="utf-8")

# Načteme celý obsah souboru do proměnné 'obsah'
obsah = f.read()

# Vypíšeme původní obsah souboru
print("Původní obsah")
print(obsah)

# Posuneme kurzor na 10. znak od začátku souboru (indexováno od 0)
# To znamená, že následující zápis nahradí znaky od tohoto místa
f.seek(10)

# Zapíšeme řetězec "Nový začátek" od 10. znaku
# Pokud bude nový text kratší než původní obsah, zbytek zůstane
# Pokud delší, přepíše původní znaky (ale nepřidá text za konec souboru)
f.write("Nový začátek")

# Zavřeme soubor – důležité pro uvolnění zdrojů a zapsání změn
f.close()


