def f(prices):
    """
    Dada uma lista de preços diários, retorna o lucro máximo possível
    comprando em um dia e vendendo em um dia futuro.
    Se não houver operação lucrativa, retorna 0.
    """
    if not prices:
        return 0

    min_price = prices[0]
    max_profit = 0

    for price in prices[1:]:
        # se for melhor vender hoje
        profit = price - min_price
        if profit > max_profit:
            max_profit = profit

        # atualiza menor preço de compra
        if price < min_price:
            min_price = price

    return max_profit
