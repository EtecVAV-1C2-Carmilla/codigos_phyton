n1 = float(input("Digite o primeiro numero:"))
n2 = float(input("Digite o segundo numero:"))
op = input("Operador (+,-,*,/):")

if op == "+":
    print("Resultado:",n1 + n2)
elif op == "-":
    print("Resultado:",n1 - n2)
elif op == "*":
    print("Resultado:", n1 * n2)
elif op == "/":
    if n2 == 0:
     print("Erro: divisao por zero!")
    else:
       print("Resultado:", n1 / n2)
else: 
   print("Operador invalido!")