r = 's'

while(r == 's') or (r == 'S'):

    n = int(input("quantos? "))
    
for i in range (1, n + 1):
    v = 0
    for j in range (1, i + 1):
        v += 1
        print (v, end=' ')
    print()
    r = str(input('deseja continuar s/n? '))