h = int(input("Hauteur du sapin : "))

for i in range(h):
    etoiles = 2*i + 1
    espaces = h - i - 1
    print(" " * espaces + "*" * etoiles)


print(" " * (h - 1) + "*")