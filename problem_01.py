# problem_01.py

def f(nums, alvo):
    """
    Retorna os indices (i, j) com nums[i] + nums[j] == alvo e i < j.
    Usa um dicionario para achar o complemento enquanto percorre a lista.
    """
    # Guarda cada valor visto e seu indice para verificar o complemento
    seen = {}
    for i, x in enumerate(nums):
        comp = alvo - x
        # Quando o complemento ja apareceu retornamos a dupla
        if comp in seen:
            return (seen[comp], i)
        seen[x] = i
    # O enunciado garante solucao, entao este erro indica algo errado
    raise ValueError("Nenhuma solucao encontrada")
