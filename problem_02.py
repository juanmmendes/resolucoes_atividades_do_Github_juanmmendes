# problem_02.py

def f(nums):
    """
    Recebe uma lista que deveria conter 1..n, mas possui um número duplicado
    e falta outro. Retorna (duplicado, faltante).
    """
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
    missing = expected_sum - unique_sum
    return (dup, missing)
