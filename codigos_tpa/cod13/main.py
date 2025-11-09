r = 's'

while(r == 's') or (r == 'S'):

    def media(v):
        return v/qtdv
        
    i = 0
    v = 0
    
    qtdv = int(input('quantos numeros tem sua lista? '))
    
    while(i <= qtdv - 1):
        x = float(input('qual seu número? '))
        i += 1
        v += x
    
    m = media(v)
    
    print (m)
    r = str(input('deseja continuar s/n? '))