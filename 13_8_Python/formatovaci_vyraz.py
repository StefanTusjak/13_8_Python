# Definujeme proměnné
jmeno = "Štefan"
vek = 34

# Používáme starší způsob formátování řetězců pomocí operátoru %
# Tento způsob využívá speciální formátovací značky:
#   %s – řetězec (string)
#   %d – celé číslo (decimal)
#   %f – desetinné číslo (float) – např. %.2f pro zaokrouhlení na 2 desetinná místa
#   %x – celé číslo v šestnáctkové soustavě (hexadecimální)
#   %o – celé číslo v osmičkové soustavě (oktalové)
#   %e – desetinné číslo ve vědecké notaci (např. 1.23e+04)
#   %% – dosadí znak procenta %

# Proměnné se dosazují jako n-tice (v závorkách) ve stejném pořadí jako značky v řetězci
text = "Jmenuji se %s a je mi %d let." % (jmeno, vek)

# Vytiskneme výsledek
print(text)
# Výstup: Jmenuji se Štefan a je mi 34 let.
