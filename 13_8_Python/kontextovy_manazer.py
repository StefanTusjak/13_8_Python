# Používáme konstrukci 'with', která zajistí bezpečné otevření souboru
# Po opuštění bloku se soubor automaticky uzavře – i při chybě
# Otevíráme soubor 'data.txt' v režimu čtení ("r") s UTF-8 kódováním
with open("data.txt", "r", encoding="utf-8") as f:
    
    # Pomocí metody read() načteme celý obsah souboru jako jeden dlouhý řetězec
    obsah = f.read()
    
    # Vytiskneme obsah souboru do konzole
    print(obsah)
