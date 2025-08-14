# Načteme modul 'os', který umožňuje pracovat se souborovým systémem a cestami
import os 

# Funkce os.getcwd() vrací aktuální pracovní adresář,
# tedy složku, ve které právě běží tento Python skript
# Například: 'C:\\Users\\Uživatel\\Documents\\MujProjekt'
# To je užitečné, pokud chceme vědět, odkud se mají číst nebo ukládat soubory

# Vypíšeme tuto cestu do konzole
print("Aktuální pracovní adresář:", os.getcwd())
