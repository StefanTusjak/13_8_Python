# Otevření (nebo vytvoření) souboru 'vystup.txt' v režimu zápisu ("w")
# Pokud soubor existuje, bude přepsán; pokud neexistuje, vytvoří se nový
# encoding="utf-8" zajistí správné zpracování českých znaků
with open("vystup.txt", "w", encoding="utf-8") as f:

    # Zápis prvního řádku - ale bez konce řádku (\n)
    f.write("Prvni radek")

    # Zápis druhého řádku - ten bude pokračovat hned za prvním, protože není odřádkování
    f.write("druhý řadek")
