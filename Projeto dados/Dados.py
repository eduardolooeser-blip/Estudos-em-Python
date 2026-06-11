import random
import time

while True:

    entrada = input("Qual dado quer rodar? (ex: 2d6) ").lower().strip()

    if "d" not in entrada:
        print("Formato inválido! Use algo como 2d6 ou d20.")
        continue

    quantidade, faces = entrada.split("d")

    if quantidade == "":
        quantidade = 1
    else:
        quantidade = int(quantidade)

    faces = int(faces)

    resultados = []

    for i in range(quantidade):
        print("Rolando...")
        time.sleep(1)

        resultado = random.randint(1, faces)
        resultados.append(resultado)

    total = sum(resultados)

    print(f"\nVocê rodou {quantidade} dados de {faces} faces.")

    for resultado in resultados:
        print(resultado)
        time.sleep(0.5)

    print(f"\nResultados: {resultados}")
    print(f"Total: {total}")

    final = input("\nQuer rodar mais dados? (y/n) ").lower().strip()

    if final == "n":
        print("Obrigado!")
        break