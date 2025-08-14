# Otevřeme soubor 'data.txt' v režimu 'a' = append (přidávání na konec souboru)
# Pokud soubor neexistuje, Python ho automaticky vytvoří
# encoding='utf-8' zajišťuje správné zpracování českých znaků a diakritiky
f = open("data.txt", "a", encoding="utf-8")

# Pomocí metody write() přidáme text na konec souboru
# \n znamená nový řádek – zajistí, že nový text začne na novém řádku
f.write("\nPridani nového textu 2")

# Po dokončení zápisu je důležité soubor uzavřít, aby se změny uložily
f.close()
