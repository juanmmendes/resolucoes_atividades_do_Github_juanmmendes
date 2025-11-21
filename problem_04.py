def f(lista):
    """
    Conta quantos numeros pares existem na lista.
    """
    contador = 0
    for numero in lista:
        # Incrementa apenas quando o numero e par
        if numero % 2 == 0:
            contador += 1
    return contador
