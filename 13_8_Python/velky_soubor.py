# Otevření (nebo vytvoření) souboru 'velky_soubr.txt' v režimu 'w' = zápis
# Pokud soubor existuje, bude přepsán
# encoding='utf-8' umožní zápis i českých znaků (např. "ř", "č", atd.)
with open("velky_soubr.txt", "w", encoding="utf-8") as f:

    # Smyčka proběhne 1 000 000krát (čísla od 1 do 1 000 000 včetně)
    for i in range(1, 1000001):

        # Každý řádek zapíše text s číslem řádku a odřádkováním
        # Např.: Řádek číslo 1 - Python je super
        f.write(f"Řádek číslo {i} - Python je super\n")
