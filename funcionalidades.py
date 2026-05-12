def adicionar_cliente(lista):
    novo_cliente = {}
    novo_cliente['nome'] = input("nome: ")
    novo_cliente['veículo'] = input("Veículo: ")
    novo_cliente['historico'] = []
    lista.append((novo_cliente))

def validar_registro(registrar_lavagem,lista):
    try:
        lista[registrar_lavagem]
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


# Não é uma funcionalidade nativa do código, apenas um sistema axuiliar de validação.
def validar_escolha(escolha, maximo):
    if escolha.isnumeric():
        escolha = int(escolha)
        if 1 <= escolha <= maximo:
            return escolha
    return False