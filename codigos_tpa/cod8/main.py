n = int(input("quantos termos você quer ver?"))
print('\n')
a = 0 
b = 1
print(f"{a}{b}", end='')
print('\n')
cont = 3
while cont <n:
    c = a+b 
    print(f"{c}", end='')
    print('\n')
    cont += 1
    a, b = b, a + b