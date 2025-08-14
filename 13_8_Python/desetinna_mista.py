# Uložíme číslo s desetinnými místy do proměnné 'cena'
cena = 123.456789

# Vypíšeme cenu s přesností na 5 desetinných míst pomocí metody format()
# {:.5f} znamená:
# - {} = zástupné místo pro hodnotu
# - : říká, že následují formátovací instrukce
# - .5f = číslo s 5 desetinnými místy (f = float)
print("Cena je {:.5f} Kč".format(cena))
