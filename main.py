#Sistema de Lavajato:
from time import sleep
import Ui 
import funcionalidades

clientes = []
Ui.titulo('Lava-jato-Santos',)   

while True:

    print("[1] Cadastrar cliente")
    print("[2] Registrar lavagem")
    print("[3] Ver relatório")
    print("[4] Sair")
    Ui.linha(18)
    escolha = (input("Escolha Oque você quer fazer: "))
    opcao = funcionalidades.validar_escolha(escolha,4)

    if opcao == 1:
        funcionalidades.adicionar_cliente(clientes)
        Ui.titulo('Cliente cadastrado! :)')

    elif opcao == 2:
        if clientes:
            
            Ui.linha(18)
            for i,c in enumerate(clientes):
                print(f"{i} - {c['nome']} ")
            Ui.linha(18)

            registrar_lavagem = (input("Registrar Lavagem de qual Cliente?: "))
            Ui.linha(18)
            if registrar_lavagem.isnumeric():
                registrar_lavagem = int(registrar_lavagem)

                if funcionalidades.validar_registro(registrar_lavagem,clientes):
                    while True: 
                        print(f"nome: {clientes[registrar_lavagem]['nome']}, Veículo: {clientes[registrar_lavagem]['veículo']}")
                        Ui.linha(18)
                        print("[1] Simples -> R$20,00")
                        print("[2] Completa -> R$35,00")
                        print("[3] Premium -> R$50,00")
                        print("[4] <- Voltar menu ")
                        Ui.linha(18)
                        tipo_lavagem = funcionalidades.validar_escolha(input("Qual tipo de Lavagem?: "),4)

                        if tipo_lavagem == 1: lavagem = { "tipo": "Simples", "valor": 20}
                        elif tipo_lavagem == 2 : lavagem = { "tipo": "Completa", "valor": 35}
                        elif tipo_lavagem == 3 : lavagem = { "tipo": "Premium", "valor": 50}
                        elif tipo_lavagem == 4: 
                            Ui.linha(18)
                            break
                        else: 
                            print("Inválido,tente novamente!")
                            continue

                        clientes[registrar_lavagem]['historico'].append(lavagem)
                        print(f"Historico de {clientes[registrar_lavagem]['nome']} atualizado!")
                        Ui.linha(18)
                        break
                        
                else:
                    print("Inválido,tente novamente! ")
            else:
                print("Inválido,tente novamente! ")
            

        else: print("Sem clientes cadastrados!"),Ui.linha(18)

    elif opcao == 3:
        print(" ")
        Ui.titulo("      RELATÓRIO GERAL       ", '=')

        mostra_resultado = funcionalidades.mostrar_relatorio(clientes)
        if clientes:
            print(f'Total de clientes cadastrados:',mostra_resultado[0])
            print('Total de lavagens realizadas:',mostra_resultado[1])
            print(f'Faturamento total: R${mostra_resultado[2]},00')

            Ui.titulo("    CLIENTE QUE MAIS GASTOU    ",)
            print(f"""Nome: {mostra_resultado[3]}
Total gasto: R${mostra_resultado[4]},00""")

            Ui.titulo("    HISTÓRICO DOS CLIENTES    ")
            for i,cliente in enumerate(clientes):
                t = 0
                print(f'[{i}] {cliente["nome"]} - {cliente["veículo"]}')
                for lavagem in cliente['historico']:
                    print(f'{lavagem["tipo"]} -> {lavagem["valor"]}')
                    t += lavagem['valor']
                    
                print(f"Total gasto: R${t},00")
                Ui.linha(18)
            print('Fim do relatório')
            input("aperte enter para voltar ao menu: ")     
        else: print('sem clientes!')
        Ui.linha(18)           
        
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
                