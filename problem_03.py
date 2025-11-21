# problem_03.py

def f(lista, busca):
    """
    Procura o nome associado ao inteiro 'busca' em uma lista de tuplas (int, nome).
    Retorna o primeiro nome encontrado com a chave dada.
    """
    for k, nome in lista:
        # Quando o inteiro bate com busca retornamos o nome equivalente
        if k == busca:
            return nome
    # Se nao achou, mostra uma excecao explicando a ausencia
    raise ValueError("Chave nao encontrada na lista")
