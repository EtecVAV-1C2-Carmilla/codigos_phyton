def intercalar_listas(lista1, lista2):
    i = j = 0
    resultado = []

    # Intercala as duas listas manualmente (sem usar sort)
    while i < len(lista1) and j < len(lista2):
        if lista1[i] <= lista2[j]:
            resultado.append(lista1[i])
            i += 1
        else:
            resultado.append(lista2[j])
            j += 1

    # Adiciona o restante dos elementos
    resultado.extend(lista1[i:])
    resultado.extend(lista2[j:])
    return resultado


while True:
    print("\n--- Combinar duas sequências ordenadas ---")

    seq1 = input("Digite a primeira sequência (sem espaços, ex: 13557910): ")
    seq2 = input("Digite a segunda sequência (sem espaços, ex: 22468810): ")

    # Converte as strings em listas de inteiros
    lista1 = [int(x) for x in seq1.split()]
    lista2 = [int(x) for x in seq2.split()]

    # Se o usuário digitou tudo junto (sem espaços), separa número por número
    if len(lista1) == 1 and len(seq1) > 1:
        lista1 = [int(x) for x in seq1]
    if len(lista2) == 1 and len(seq2) > 1:
        lista2 = [int(x) for x in seq2]

    resultado = intercalar_listas(lista1, lista2)
    print("Resultado:", ''.join(str(x) for x in resultado))

    continuar = input("Deseja continuar (s/n)? ").strip().lower()
    if continuar != 's':
        print("Programa encerrado.")
        break