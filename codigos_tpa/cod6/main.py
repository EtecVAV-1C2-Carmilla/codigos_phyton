soma = 0

for i in range(5):
    numero = int(input(f"digite o {i + 1}° numero: "))

    fatorial = 1
    
    for j in range(1, numero + 1):
        fatorial *= j

        soma += fatorial

        print(f"a soma dos fatoriais e: {soma}")