def f(x, y):
    """
    Intercala os elementos de x e y em um unico resultado.
    """
    resultado = []
    for i in range(len(x)):
        # Adiciona x[i] e y[i] alternadamente
        resultado.append(x[i])
        resultado.append(y[i])
    return resultado
