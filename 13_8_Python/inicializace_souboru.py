# Otevření souboru 'data.txt' v režimu pro čtení ("r") s kódováním UTF-8
soubor = open("data.txt", "r", encoding="utf-8")

# První průchod – čteme celý soubor řádek po řádku pomocí for smyčky
for radek in soubor:
    # Každý řádek vytiskneme bez koncového \n (pomocí strip)
    print(radek.strip())

# POZOR: Po této smyčce je "čtecí kurzor" na konci souboru,
# takže další pokusy o čtení už NEVRÁTÍ žádná data, pokud neprovedeme soubor.seek(0)

# Pokusíme se přečíst 10 znaků – ale protože jsme už na konci souboru, vrátí prázdný řetězec
print(soubor.read(10))  # Výstup: ''

# Pokusíme se načíst první a druhý řádek – ale jsme stále na konci
prvni_radek = soubor.readline()
druhy_radek = soubor.readline()

# Výpis – ale obě proměnné budou prázdné
print("První dva řádky")
print("1", prvni_radek.strip())   # Výstup: ''
print("2.", druhy_radek.strip())  # Výstup: ''

# Pokusíme se načíst všechny zbývající řádky do seznamu – výsledek bude prázdný seznam
radky = soubor.readlines()
print("Všechny řádky")
print(radky)  # Výstup: []

# Uzavření souboru – vždy na konci práce se souborem!
soubor.close()
