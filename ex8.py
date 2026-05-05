numeros = [1, 3, 5, 7, 9, 2, 4, 6, 8, 10]

n = int(input("Digite um número: "))

if n in numeros:
    print("Está na lista!")
    print("Posição:", numeros.index(n))
else:
    print("Não está na lista")