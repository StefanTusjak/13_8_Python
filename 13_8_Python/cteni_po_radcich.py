# Otevřeme soubor 'velky_soubr.txt' pro čtení ('r') s kódováním UTF-8
# Konstrukce 'with open(...) as f:' zajistí automatické uzavření souboru po skončení práce
with open("velky_soubr.txt", "r", encoding="utf-8") as f:

    # Pomocí 'enumerate' získáváme jak číslo řádku (i), tak i jeho obsah (radek)
    # 'start=1' znamená, že číslování řádků začne od 1 (ne od 0)
    for i, radek in enumerate(f, start=1):

        # Vytiskneme obsah řádku, ale odstraníme bílé znaky na začátku/konci (např. \n na konci řádku)
        print(radek.strip())

        # Pokud jsme již přečetli 100 řádků, přerušíme smyčku
        if i >= 100:
            break
