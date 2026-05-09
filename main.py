def coin_change(coins, amount, memo={}):
    if amount in memo:
        return memo[amount]
    if amount == 0:
        return 0
    if amount < 0:
        return float('inf')
    
    min_coins = float('inf')
    for coin in coins:
        result = coin_change(coins, amount - coin, memo)
        min_coins = min(min_coins, result + 1)
    
    memo[amount] = min_coins
    return min_coins

print(coin_change([1, 5, 10, 25], 36))  # 3  (25+10+1)
