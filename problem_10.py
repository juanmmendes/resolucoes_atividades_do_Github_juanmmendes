def f(nums):
    # Retorna True se o tamanho da lista for diferente do tamanho do conjunto formado a partir dela.
    # Isso indica que algum elemento foi "eliminado" ao virar set, logo havia duplicata.
    return len(nums) != len(set(nums))
