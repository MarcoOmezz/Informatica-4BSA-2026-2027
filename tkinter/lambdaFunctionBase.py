def doppio(numero):
    return numero*2

print(doppio(5))


#lambda

doppio2 = lambda n=2: doppio(n)

print(doppio2())