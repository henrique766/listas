frutas = ["maçã", "banana", "uva", "laranja", "pera"]

remover = input("Qual fruta deseja remover? ")

if remover in frutas:
    frutas.remove(remover)
else:
    print("Fruta não encontrada")

print("Lista atualizada:", frutas)