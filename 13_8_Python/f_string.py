# Definujeme proměnné
jmeno = "Pavel"
vek = 25 

# Použití f-stringu (formátovaný řetězec) – proměnné se vkládají přímo do textu pomocí {}
# Výhodou je přehlednost a čitelnost (od Pythonu 3.6)
print(f"Ahoj, jmenuji se {jmeno} a je mi {vek} let.")
# Výstup: Ahoj, jmenuji se Pavel a je mi 25 let.

# Nová sada proměnných
name = "Pepa"
vek = 30
povolani = "kouzelník"

# Vytvoření vícenásobného řádku pomocí trojitých uvozovek (multiline string)
# Opět použijeme f-string – proměnné jsou nahrazeny svými hodnotami
zprava = f"""
Jmenuji se {name},
je mi {vek},
a jsem {povolani}
"""

# Vytiskneme vytvořenou vícenásobnou zprávu
print(zprava)
# Výstup:
# Jmenuji se Pepa,
# je mi 30,
# a jsem kouzelník

# Vytvoření slovníku se dvěma klíči: 'jmeno' a 'prijmeni'
zamestnanci = {"jmeno": "Stefan", "prijmeni": "Tusjak"}

# Přístup ke slovníku uvnitř f-stringu – pomocí hranatých závorek
# Je potřeba dát uvozovky kolem klíče ve slovníku
print(f"Jmenuji se {zamestnanci['jmeno']} {zamestnanci['prijmeni']}")
# Výstup: Jmenuji se Stefan Tusjak
