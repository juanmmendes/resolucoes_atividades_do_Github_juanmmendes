def f(nums):
    """
    Dada uma lista nums, retorna lista output onde
    output[i] é o produto de todos os elementos de nums, exceto nums[i].
    """
    n = len(nums)
    if n == 0:
        return []

    # Primeiro, produtos prefixo
    output = [1] * n
    prefix = 1
    for i in range(n):
        output[i] = prefix
        prefix *= nums[i]

    # Depois, multiplicamos pelos produtos sufixo
    suffix = 1
    for i in range(n - 1, -1, -1):
        output[i] *= suffix
        suffix *= nums[i]

    return output
