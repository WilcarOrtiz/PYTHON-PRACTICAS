# Dado un numero positivo mayor que cero , queremos contar cuantas veces aparece el numero 1
def contar(numero):
    """
    Fucnion que cuenta el numero 1
    """
    val = round(numero/10)

    if val>=2:
        resultado = 11
    else :
        resultado = 11 + val
        
    print("resultado: ", resultado)
    """
        cont = 0
    for item in range(numero+1):
        numero  = str(item)
        
        if numero>19:
            for digito in numero:
                if digito == '1':
                    cont+=1
                
    """

    return {"Cantidad de 1 en el numero ingresado: ": resultado}

print(contar(10))