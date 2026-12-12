import time
input("escreva helloword o mais rapido possivel apos clicar ENTER")
inicio=time.time()
texto=input()
fim=time.time()
total=fim-inicio

if texto == 'print("helloword")':
    print(total)
else:
    print("voce escreveu errado")