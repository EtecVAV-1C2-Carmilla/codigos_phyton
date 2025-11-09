lista = list(map(int, input("Digite os números da lista separados por espaço: ").split()))
c = int(input("Digite o valor de C: "))

encontrou = False
for i in range(len(lista)):
    for j in range(i + 1, len(lista)):
        if lista[i] * lista[j] == c:
            print(f"Resultado: {lista[i]} e {lista[j]}")
            encontrou = True
            break
    if encontrou:
        break

if not encontrou:
    print("Resultado: esse numero não é encontrado")