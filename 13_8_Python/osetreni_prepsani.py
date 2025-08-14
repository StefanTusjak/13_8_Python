# Načteme modul os, který slouží pro práci se soubory a cestami v systému
import os 

# Pomocí os.path.exists() ověříme, zda soubor 'data2.txt' již existuje
if os.path.exists("data2.txt"):
    # Pokud soubor existuje, vypíšeme hlášku a nic nevytváříme
    print("Ukončuji operaci")
else:
    # Pokud soubor neexistuje, otevřeme ho v režimu 'w' (write = zápis)
    # Tento režim vytvoří nový soubor, nebo přepíše existující
    file = open("data2.txt", "w", encoding="utf-8")

    # Zapíšeme do něj jeden řádek textu
    file.write("Nový řádek v novém souboru")

    # Zavřeme soubor, aby se změny uložily
    file.close()
