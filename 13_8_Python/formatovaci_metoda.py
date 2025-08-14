# Definujeme proměnné
jmeno = "Štefan"
vek = 34

# Vytváříme text pomocí metody .format()
# Do složených závorek {} se dosadí hodnoty z metody format() podle pořadí
# V tomto případě se dosadí "Petr" místo prvního {} a 25 místo druhého {}
text = "Jmenuji se {} a je mi {} let".format("Petr", 25)

# Pokud bychom chtěli použít proměnné jmeno a vek, můžeme to napsat takto:
text = "Jmenuji se {} a je mi {} let".format(jmeno, vek)

# Vytiskneme výsledný text
print(text)
# Výstup: Jmenuji se Petr a je mi 25 let
