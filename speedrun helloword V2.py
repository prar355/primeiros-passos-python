import time

while True:
    input("Escreva helloworld o mais rapido possivel apos clicar ENTER")
    inicio = time.time()
    texto = input()
    fim = time.time()
    total = fim - inicio

    if texto == 'print("helloworld")':
        print(f"Seu tempo: {total:.2f} segundos")
    else:
        print("Voce escreveu errado")

    continuar = input("Tentar novamente? (s/n): ").lower()
    if continuar == "n":
        break