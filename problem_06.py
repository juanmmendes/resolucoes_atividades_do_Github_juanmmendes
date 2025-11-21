def f(x):
    alvo = x
    digitos = "123456789"
    sinais = ["+", "-", ""]
    resultados = []

    def gerar(pos, expr):
        # pos é a posição do próximo dígito em digitos
        if pos == len(digitos):
            # já usamos de 1 a 9, agora avalia
            if eval(expr) == alvo:
                resultados.append(expr + "==" + str(alvo))
            return

        for s in sinais:
            # adiciona sinal (ou nada) + próximo dígito
            gerar(pos + 1, expr + s + digitos[pos])

    # começa com o primeiro dígito "1"
    gerar(1, digitos[0])

    return resultados
