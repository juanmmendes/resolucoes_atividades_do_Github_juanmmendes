def f(x):
    alvo = x
    digitos = "123456789"
    sinais = ["+", "-", ""]
    resultados = []

    def gerar(pos, expr):
        # pos indica o proximo digito da sequencia 1..9 a ser anexado
        if pos == len(digitos):
            # Avalia a expressao completa e guarda quando bate com alvo
            if eval(expr) == alvo:
                resultados.append(expr + "==" + str(alvo))
            return

        for s in sinais:
            # Adiciona um sinal (ou nada) seguido do digito na expressao
            gerar(pos + 1, expr + s + digitos[pos])

    # Comeca com o digito '1' e vai concatenando os outros
    gerar(1, digitos[0])

    return resultados
