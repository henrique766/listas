import random

numeros = []

for i in range(10):
    numeros.append(random.randint(1, 100))

print("Original:", numeros)
print("Crescente:", sorted(numeros))
print("Decrescente:", sorted(numeros, reverse=True))