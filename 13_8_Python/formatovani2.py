# Metoda ljust(šířka, znak) - zarovná text doleva, zbytek doplní zadaným znakem
print("5".ljust(5, "x"))
# Výstup: '5xxxx'
# Vysvětlení: číslice "5" je vlevo, a zbytek do délky 5 doplněn znakem 'x'

# Metoda rjust(šířka, znak) - zarovná text doprava, doplní zleva zadaným znakem
print("5".rjust(5, "x"))
# Výstup: 'xxxx5'
# Vysvětlení: číslice "5" je vpravo, zleva doplněno 'x'

# Metoda center(šířka, znak) - vycentruje text, z obou stran doplní zadaný znak
print("5".center(5, "x"))
# Výstup: 'xx5xx'
# Vysvětlení: "5" je uprostřed, zleva i zprava dva znaky 'x'

# Metoda zfill(šířka) - doplní číslo zleva nulami (používá se u číselných řetězců)
print("5".zfill(5))
# Výstup: '00005'
# Vysvětlení: zleva doplněno nulami tak, aby řetězec měl délku 5
