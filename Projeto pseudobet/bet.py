import random

Moedas = 100

while True:

    while True:

        print(f"\nSaldo atual: {Moedas} moedas")

        entrada = int(input("Quantas moedas queres apostar?\n"))
        if entrada > Moedas:
            print("entrada superior ao saldo, tente novamente.")
            continue
        if entrada <= 0:
            print("a aposta deve ter valor positivo.")
            continue
        break

    while True:
        aposta = int(input("Escolha um numero de 1 a 6:\n"))
        if aposta < 1 or aposta > 6:
            print("número deve ser de 1 a 6, escolha novamente")
            continue
        break
                
    resultado = random.randint(1,6)
    print(f" o resultado do dado foi: {resultado}")

    if resultado == aposta:
       print("Você Venceu!")
       Moedas += entrada
    else:
        Moedas -= entrada
        print("Você Perdeu!")
    print(f"você tem {Moedas} moedas")

    if Moedas <= 0:
        print("Fim de jogo, sem mais moedas restantes")
        break