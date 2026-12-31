def calculation(a,b):
    return (a+b,a-b)

somme,diff=calculation(12,5)
somme,diff=calculation(17,-7)

assert calculation(12,5)==(17,7)
assert calculation(5,12)==(17,-7)