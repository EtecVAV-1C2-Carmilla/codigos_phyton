def pr(x):
    return x > 1 and all(x % i for i in range(2, int(x**0.5) + 1))

n = int(input("Digite um número: "))

menor = n
while not pr(menor):
    menor += 1

maior = n
while maior > 1 and not pr(maior):
    maior -= 1

print(f"Maior numero primo ≤ {n}: {maior}")
print(f"Menor numero primo ≥ {n}: {menor}")