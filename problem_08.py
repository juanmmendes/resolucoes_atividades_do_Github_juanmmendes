def f(nums):
    """
    Para cada posicao i retorna o produto de todos os elementos exceto nums[i].
    Usa prefixos e sufixos para calcular sem divisao.
    """
    n = len(nums)
    if n == 0:
        return []

    # Inicializa output com produtos prefixo (antes de i)
    output = [1] * n
    prefix = 1
    for i in range(n):
        output[i] = prefix
        prefix *= nums[i]

    # Multiplica pelos produtos sufixo (depois de i) para fechar o resultado
    suffix = 1
    for i in range(n - 1, -1, -1):
        output[i] *= suffix
        suffix *= nums[i]

    return output
