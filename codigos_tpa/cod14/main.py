def eh_primo(n):
    if n < 1:
        return None
    if n == 1:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False

    for i in range(3, int(n ** 0.5) + 1, 2):
        if n % i == 0:
            return False
    return True


while True:
    print("\n--- Verificar se um número é primo ---")
    n = int(input("Digite um número inteiro: "))

    resultado = eh_primo(n)

    if resultado is None:
        print("O número é menor que 1. Retorno: None")
    elif resultado:
        print(f"O número {n} é primo. Retorno: True")
    else:
        print(f"O número {n} não é primo. Retorno: False")

    continuar = input("\nDeseja continuar (s/n)? ").strip().lower()
    if continuar != 's':
        print("Programa encerrado.")
        break