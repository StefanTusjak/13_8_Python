# Definujeme funkci, která čte soubor po řádcích
# Používá klíčové slovo 'yield', takže se jedná o GENERÁTOR (vrací hodnoty postupně)
def cti_soubor_po_radcich(soubor):
    # Otevřeme soubor v režimu pro čtení ("r") s UTF-8 kódováním
    with open(soubor, "r", encoding="utf-8") as f:
        # Pro každý řádek v souboru:
        for radek in f:
            # Vrátíme řádek bez bílých znaků na začátku/konci (hlavně bez \n)
            yield radek.strip()
            # Poznámka: díky 'yield' se čtení nezastaví, ale čeká na další požadavek

# Informativní výpis do konzole
print("Generator cteni")

# Použijeme enumerate() pro číslování řádků (začínáme od 1)
# Voláme generátorovou funkci, která vrací řádky ze souboru "velky_soubr.txt"
for i, radek in enumerate(cti_soubor_po_radcich("velky_soubr.txt"), start=1):
    # Vytiskneme každý načtený řádek
    print(radek)

    # Po 5 řádcích smyčku přerušíme (např. pro testování nebo omezený náhled)
    if i >= 5:
        break
