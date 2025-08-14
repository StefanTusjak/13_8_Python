# Otevření souboru 'data.txt' v režimu pro čtení ("r") s UTF-8 kódováním
f = open("data.txt", "r", encoding="utf-8")

# Pomocí metody tell() zjistíme aktuální pozici čtecího kurzoru v souboru
# Na začátku je kurzor na pozici 0 (tedy úplný začátek souboru)
print("Pozice kurzoru na začátku", f.tell())

# Přečteme 5 znaků ze souboru (kurzor se posune o 5 znaků dál)
f.read(5)

# Opět zjistíme aktuální pozici kurzoru – bude to 5, pokud každý znak měl 1 bajt
print("Pozice kurzoru po přečtení", f.tell())

# Zavřeme soubor – vždy po dokončení práce
f.close()
