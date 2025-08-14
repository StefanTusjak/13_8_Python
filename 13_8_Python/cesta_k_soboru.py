# Otevření souboru pomocí absolutní cesty (od kořene disku až po soubor)
# POZOR: V Pythonu je nutné používat buď dvojité zpětné lomítko \\ nebo tzv. "raw string" r"...",
# protože \t, \n a další kombinace mají speciální význam (tzv. escape sekvence).
# Například "\t" je tabulátor – takže by Python mohl špatně pochopit cestu.
# Správně:
soubor_abs = open("C:\\Users\\tusja\\OneDrive\\Plocha\\13_8_Python\\text.txt")

# Alternativně (přehlednější pro Windows cesty):
# soubor_abs = open(r"C:\Users\tusja\OneDrive\Plocha\13_8_Python\text.txt")

# Otevření souboru pomocí relativní cesty
# To znamená, že soubor 'text.txt' musí být ve stejné složce, odkud se spouští tento skript
soubor_rel = open("text.txt")
