def f(prices):
    """
    Retorna o lucro maximo comprando e vendendo uma vez em dias diferentes.
    """
    if not prices:
        return 0

    min_price = prices[0]
    max_profit = 0

    for price in prices[1:]:
        # Calcula o lucro vendendo hoje com base no menor preco de compra
        profit = price - min_price
        if profit > max_profit:
            max_profit = profit

        # Atualiza a menor preco possivel para futuras operacoes
        if price < min_price:
            min_price = price

    return max_profit
