# problem_03.py

def f(lista, busca):
    """
    Busca linear pelo nome associado ao inteiro 'busca' em uma lista
    de tuplas (inteiro, nome).
    """
    for k, nome in lista:
        if k == busca:
            return nome
    raise ValueError("Chave não encontrada na lista")
