# problem_01.py

def f(nums, alvo):
    """
    Retorna os índices (i, j) tais que nums[i] + nums[j] == alvo.
    Garante i < j conforme a lógica do dict 'seen'.
    """
    seen = {}  # valor -> índice
    for i, x in enumerate(nums):
        comp = alvo - x
        if comp in seen:
            return (seen[comp], i)
        seen[x] = i
    # Pelo enunciado sempre há solução; isto é apenas um fallback defensivo.
    raise ValueError("Nenhuma solução encontrada")
