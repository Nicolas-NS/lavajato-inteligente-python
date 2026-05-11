#Sistema de Lavajato:
from time import sleep

def linha():
    print('-'*18)

def titulo(titulo):
    linha()
    print("",titulo)
    linha()

def validar_escolha(escolha, maximo):
    if escolha.isnumeric():
        escolha = int(escolha)
        if 1 <= escolha <= maximo:
            return escolha
    return False

clientes = []

def adicionar_cliente():
    novo_cliente = {}
    novo_cliente['nome'] = input("nome: ")
    novo_cliente['veículo'] = input("Veículo: ")
    novo_cliente['historico'] = []
    clientes.append((novo_cliente))

def validar_registro(registrar_lavagem):
    try:
        clientes[registrar_lavagem]
        return True
    except IndexError:
        return False
    

def mostrar_relatorio(lista):
    total_clientes = len(lista)
    total_lavagem = 0
    faturamento = 0

    maior_valor = 0
    dono_maiorvalor = None
    for cliente in lista:
        total_valorcliente = 0
        total_lavagem += len(cliente['historico'])
        
        for lavagem in cliente['historico']:
            faturamento += lavagem['valor']
            total_valorcliente += lavagem['valor']

        if total_valorcliente >= maior_valor:
            maior_valor = total_valorcliente
            dono_maiorvalor = cliente['nome']

    return total_clientes,total_lavagem,faturamento,dono_maiorvalor,maior_valor
               

titulo('Lava-jato-Santos')   
while True:

    print("[1] Cadastrar cliente")
    print("[2] Registrar lavagem")
    print("[3] Ver relatório")
    print("[4] Sair")
    linha()
    escolha = (input("Escolha Oque você quer fazer: "))
    opcao = validar_escolha(escolha,4)

    if opcao == 1:
        adicionar_cliente()

        linha()
        print('Cliente cadastrado! :).')
        linha()

    elif opcao == 2:
        if clientes:
            
            linha()
            for i,c in enumerate(clientes):
                print(f"{i} - {c['nome']} ")
            linha()

            registrar_lavagem = (input("Registrar Lavagem de qual Cliente?: "))
            linha()
            if registrar_lavagem.isnumeric():
                registrar_lavagem = int(registrar_lavagem)

                if validar_registro(registrar_lavagem):
                    while True: 
                        print(f"nome: {clientes[registrar_lavagem]['nome']}, Veículo: {clientes[registrar_lavagem]['veículo']}")
                        linha()
                        print("[1] Simples -> R$20,00")
                        print("[2] Completa -> R$35,00")
                        print("[3] Premium -> R$50,00")
                        print("[4] <- Voltar menu ")
                        linha()
                        tipo_lavagem = validar_escolha(input("Qual tipo de Lavagem?: "),4)

                        if tipo_lavagem == 1: lavagem = { "tipo": "Simples", "valor": 20}
                        elif tipo_lavagem == 2 : lavagem = { "tipo": "Completa", "valor": 35}
                        elif tipo_lavagem == 3 : lavagem = { "tipo": "Premium", "valor": 50}
                        elif tipo_lavagem == 4: 
                            linha()
                            break
                        else: 
                            print("Inválido,tente novamente!")
                            continue

                        clientes[registrar_lavagem]['historico'].append(lavagem)
                        print(f"Historico de {clientes[registrar_lavagem]['nome']} atualizado!")
                        linha()
                        break
                        
                else:
                    print("Inválido,tente novamente! ")
            else:
                print("Inválido,tente novamente! ")
            

        else: print("Sem clientes cadastrados!"),linha()

    elif opcao == 3:
        print("==============================")
        print("        RELATÓRIO GERAL       ")       
        print("==============================")
        mostra_resultado = mostrar_relatorio(clientes)
        if clientes:
            print(f'Total de clientes cadastrados:',mostra_resultado[0])
            print('Total de lavagens realizadas:',mostra_resultado[1])
            print(f'Faturamento total: R${mostra_resultado[2]},00')
        
            print("------------------------------") 
            print("   CLIENTE QUE MAIS GASTOU    ")
            print("------------------------------")
            print(f"""Nome: {mostra_resultado[3]}
Total gasto: R${mostra_resultado[4]},00""")
            print("------------------------------")
            print("    HISTÓRICO DOS CLIENTES    ")
            print("------------------------------")

            for i,cliente in enumerate(clientes):
                t = 0
                print(f'[{i}] {cliente["nome"]} - {cliente["veículo"]}')
                for lavagem in cliente['historico']:
                    print(f'{lavagem["tipo"]} -> {lavagem["valor"]}')
                    t += lavagem['valor']
                    
                print(f"Total gasto: R${t},00")
                linha()
            print('Fim do relatório')
            input("aperte enter para voltar ao menu: ")     
        else: print('sem clientes!')
        linha()           
        
    elif opcao == 4:
        print('Saindo',end="",flush=True)
        for i in range(0,3):
            sleep(0.5)
            print(".", end="",flush=True)
        print('')
        print("""Muito obrigado por usar nosso programa.
              Fim! :)""")
        break

    else: print("opção inválida, tente novamente")
                









    # ==============================
    #       RELATÓRIO GERAL
    # ==============================

    # Total de clientes cadastrados: 3
    # Total de lavagens realizadas: 7
    # Faturamento total: R$ 245.00

    # ------------------------------
    # CLIENTE QUE MAIS GASTOU
    # ------------------------------
    # Nome: João
    # Total gasto: R$ 120.00

    # print("------------------------------")
    # print("HISTÓRICO DOS CLIENTES")
    # print("------------------------------")

    # [1] João - carro
    # Lavagens:
    #  - Premium → R$ 50
    #  - Completa → R$ 35
    #  - Premium → R$ 35

    # Total gasto: R$ 120
    # ------------------------------

    # [2] Maria - moto
    # Lavagens:
    #  - Simples → R$ 20
    # Total gasto: R$ 20
    # ------------------------------

    # [3] Carlos - caminhão
    # Lavagens:
    #  - Premium → R$ 50
    #  - Premium → R$ 55

    # Total gasto: R$ 105
    # ------------------------------

    # Fim do relatório.















                

