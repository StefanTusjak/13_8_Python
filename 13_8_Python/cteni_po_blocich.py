# Používáme konstrukci 'with', která zajistí automatické uzavření souboru po skončení bloku
# Otevíráme soubor 'velky_soubr.txt' v režimu pro čtení ("r")
# encoding="utf-8" - aby se správně zobrazovaly české znaky
with open("velky_soubr.txt", "r", encoding="utf-8") as f:

    # Nekonečný cyklus - dokud neukončíme pomocí break
    while True:

        # Načteme vždy 10 znaků ze souboru (tzv. blokově)
        blok = f.read(10)

        # Pokud už nebylo nic načteno (konec souboru), tak ukončíme smyčku
        if not blok:
            break

        # Vytiskneme první 50 znaků bloku a přidáme "..."
        # ALE! Ve skutečnosti má 'blok' maximálně 10 znaků, takže [:50] je zbytečné
        # Možná autor zamýšlel, že bude číst větší bloky (např. 1000 znaků)
        print(blok[:50] + "...")

