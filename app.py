def iniciar_maquina():
    porta = input("porta fechada? (sim ou nao): ")
    if porta.lower()== "sim":
        print("porta ok")
        pressao = int(input("informe a pressao do vacuo: "))
        print("porta ok")
        if pressao >= 80:
            print("vacuo atingido com sucesso")
            tempo_selagem= int(input("tempo de selagem (segundos): "))
            print(f"selando por {tempo_selagem} segundos...")
            print("embalagem finalizada com sucesso")
        else:
            print("erro: pressao insuficiente")
            print("pressione no reset")

    else:
        print("porta aberta - naoe é posso iniciar")

while True:
    iniciar_maquina()

    repetir = input("deseja iniciar outro ciclo (sim ou nao/): ")
    if repetir.lower() != "sim":
        print("desligando sistema...")
        break
        



