# ==== ŠÍŘKA ====
# Výchozí zarovnání bez specifikace šířky
print("|{}|".format("desktop"))
# Výstup: |desktop|

# Určíme minimální šířku 15 znaků (zbytek je doplněn mezerami zprava)
print("|{:15}|".format("desktop"))
# Výstup: |desktop        |

# ==== ZAROVNÁNÍ ====
# Zarovnání doprava (pravý okraj), vyplnění mezerami
print("|{:>15}|".format("desktop"))
# Výstup: |        desktop|

# Zarovnání doprava, ale mezery nahrazeny znakem #
print("|{:#>15}|".format("desktop"))
# Výstup: |########desktop|

# Zarovnání doleva (levý okraj), zbytek doplněn mezerami
print("|{:<15}|".format("desktop"))
# Výstup: |desktop        |

# Zarovnání na střed (centrování), zbytek doplněn mezerami
print("|{:^15}|".format("desktop"))
# Výstup: |   desktop     |

# (Volitelně) Zarovnání na střed s vyplněním jiným znakem (např. pomlčkou)
print("|{:-^15}|".format("desktop"))
# Výstup: |---desktop----|
