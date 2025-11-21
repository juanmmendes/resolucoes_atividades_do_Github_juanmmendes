def f(x, y):
    """
    Calcula a regressão linear simples y = a + b*x
    Retorna [a, b], onde:
    - a é o intercepto
    - b é o coeficiente angular (inclinação)
    """
    n = len(x)
    if n == 0 or n != len(y):
        raise ValueError("Listas x e y devem ter mesmo tamanho e não podem ser vazias.")

    # converter para float pra evitar integer division estranha
    x_vals = [float(v) for v in x]
    y_vals = [float(v) for v in y]

    mean_x = sum(x_vals) / n
    mean_y = sum(y_vals) / n

    num = 0.0  # numerador de b: sum((xi - x̄)(yi - ȳ))
    den = 0.0  # denominador de b: sum((xi - x̄)^2)

    for xi, yi in zip(x_vals, y_vals):
        dx = xi - mean_x
        dy = yi - mean_y
        num += dx * dy
        den += dx * dx

    # evita divisão por zero se todos x forem iguais
    if den == 0:
        raise ValueError("Não é possível ajustar regressão quando todos os x são iguais.")

    b = num / den
    a = mean_y - b * mean_x

    return [a, b]
