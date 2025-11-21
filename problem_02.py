# problem_02.py

def f(nums):
    """
    Recebe uma lista que devia conter 1..n, mas tem um numero duplicado e outro faltando.
    Retorna (duplicado, faltante) calculando o conjunto unico e a soma esperada.
    """
    # Usa um set para detectar o valor que apareceu duas vezes
    seen = set()
    dup = None
    for x in nums:
        if x in seen:
            dup = x
        else:
            seen.add(x)

    n = len(nums)
    expected_sum = n * (n + 1) // 2
    unique_sum = sum(seen)
    # A diferenca entre soma esperada e unica revela o faltante
    missing = expected_sum - unique_sum
    return (dup, missing)
