# Pokusíme se vytvořit nový soubor pomocí try-except bloku
try:
    # Otevření souboru v režimu "x" (exclusive creation)
    # Tento režim vytvoří nový soubor – pokud už existuje, vyvolá výjimku FileExistsError
    file = open("new_file.txt", "x", encoding="utf-8")

    # Zápis textu do právě vytvořeného souboru
    file.write("Poprvé vytvořený soubor")

    # Zavření souboru
    file.close()

# Pokud soubor už existuje, dojde k vyvolání výjimky FileExistsError
# Zde ji zachytíme a vypíšeme hlášku
except FileExistsError:
    print("Soubor již existuje")
