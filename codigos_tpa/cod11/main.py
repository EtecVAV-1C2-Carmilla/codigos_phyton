while True:
    print("\n--- Separar números positivos e negativos ---")

    numeros = []
    for i in range(8):
        n = int(input(f"Digite o {i+1}º número inteiro: "))
        numeros.append(n)

    positivos = []
    negativos = []

    # Separa os números
    for num in numeros:
        if num >= 0:
            positivos.append(num)
        else:
            negativos.append(num)

    print("\nVetor original:", numeros)
    print("Vetor de positivos:", positivos)
    print("Vetor de negativos:", negativos)

    continuar = input("\nDeseja continuar (s/n)? ").strip().lower()
    if continuar != 's':
        print("Programa encerrado.")
        break