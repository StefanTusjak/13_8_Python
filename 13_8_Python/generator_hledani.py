# Definujeme generátorovou funkci, která hledá řádky obsahující zadaný text
def najdi_radky_obsahujici(soubor, hledany_text):
    # Otevření souboru pro čtení s kódováním UTF-8
    with open(soubor, "r", encoding="utf-8") as f:
        # enumerate() dává číslování řádků, začínáme od 1 (cislo_radku = pořadí)
        for cislo_radku, radek in enumerate(f, start=1):
            # Pokud hledaný text je obsažen v řádku
            if hledany_text in radek:
                # Vraťme (pomocí yield) dvojici: číslo řádku a jeho obsah bez \n
                yield cislo_radku, radek.strip()

# Informativní výpis na začátku programu
print("Hledaní v souboru")

# Spuštění generátoru pro hledání řádků obsahujících text "55555"
for cislo, obsah in najdi_radky_obsahujici("velky_soubr.txt", "55555"):
    # Vytiskneme číslo řádku a odpovídající řádek
    print(f"Řádek {cislo}: {obsah}")
