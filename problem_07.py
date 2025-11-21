def f(x, y):
    """
    Ajusta uma regressao linear simples y = a + b*x e retorna [a, b].
    """
    n = len(x)
    if n == 0 or n != len(y):
        raise ValueError("Listas x e y devem ter mesmo tamanho e nao podem ser vazias.")

    # Converte para float para evitar divisao inteira
    x_vals = [float(v) for v in x]
    y_vals = [float(v) for v in y]

    mean_x = sum(x_vals) / n
    mean_y = sum(y_vals) / n

    num = 0.0  # numerador de b: soma de (xi - media_x)*(yi - media_y)
    den = 0.0  # denominador de b: soma de (xi - media_x)^2

    for xi, yi in zip(x_vals, y_vals):
        dx = xi - mean_x
        dy = yi - mean_y
        num += dx * dy
        den += dx * dx

    # Se todos os x sao iguais nao da para definir inclinacao
    if den == 0:
        raise ValueError("Nao e possivel ajustar regressao quando todos os x sao iguais.")

    b = num / den
    a = mean_y - b * mean_x

    return [a, b]
