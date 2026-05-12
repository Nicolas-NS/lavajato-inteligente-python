def titulo(titulo,carat='-'):
    tam = len(titulo) + 2
    linha(tam,carat)
    print("",titulo)
    linha(tam,carat)

def linha(tam, caracter='-'):
    print(caracter*tam)

