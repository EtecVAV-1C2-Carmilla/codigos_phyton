f = 0.0
c = 0.0

tipo = input("Digite 'f' para fahrenheit e 'c' para celsius ")
if tipo == 'f' or tipo == 'F':
    f = float(input("Digite a temperatura em fahrenheit:"))
    c = (5/9) * (f - 32)
    print(f"{f}F equivalem a {c:.2f}C")

elif tipo == 'C' or tipo == 'c':
    c = float(input("Digite a temperatura em Celsius:"))
    f = (c * 9/5) + 32 
    print(f"{c}C equivalem a {f:.2f}F")
else:
    print("Opcao invalida")