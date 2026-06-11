import random

while True:
    resultados_finais = []

    simuladas = int(input("quantas simulações queres fazer?"))

    testes = int(input("quantos testes por simulação?"))

    for simulação in range(simuladas):

        acertos = 0

        for i in range(testes):

            numero1 = random.randint(1,5)
            numero2 = random.randint(1,25)
            print( numero1 ,numero2 )
            
            if numero1 == 5 and numero2 == 5:
                acertos += 1

        resultados_finais.append(acertos)

        print("resultados das simulações")
        print("resultados_finais")

        media = sum(resultados_finais) / len(resultados_finais)

        print(f"\nSimulações: {simuladas}")
        print(f"Testes por simulação: {testes}")
        print(f"Média de acertos: {media:.2f}")
        print(f"Menor resultado: {min(resultados_finais)}")
        print(f"Maior resultado: {max(resultados_finais)}")
        acertos_totais = sum(resultados_finais)
        total_testes = simuladas * testes
        porcentagem = (acertos_totais / total_testes )

        melhor_resultado = max(resultados_finais)
        pior_resultado = min(resultados_finais)

        melhor_simulacao = resultados_finais.index(melhor_resultado) + 1
        pior_simulacao = resultados_finais.index(pior_resultado) + 1

        print(f"taxa geral de acertos: {porcentagem:.3f}%")

        print(
            f"melhor simulação: #{melhor_simulacao}"
            f"com {melhor_resultado} acertos"
        )
        
        print(
            f"pior simulação: #{pior_simulacao} "
            f"com {pior_resultado} acertos"
        )
    repetir = input("quer repetir algum teste? s ou n ")
    if repetir == "n":
        break

