import math

# --- 2.1 Recursividad Ingenua ---
# Complejidad: O(|coins|^m) Tiempo | O(m) Memoria
def coin_change_recursive(coins, amount):
    if amount == 0:
        return 0
    if amount < 0:
        return math.inf
    
    min_coins = math.inf
    for coin in coins:
        res = coin_change_recursive(coins, amount - coin)
        if res != math.inf:
            min_coins = min(min_coins, res + 1)
            
    return min_coins

# --- 2.2 Memoización (Top-Down) ---
# Complejidad: O(m * |coins|) Tiempo | O(m) Memoria
def coin_change_memoization(coins, amount, memo=None):
    if memo is None:
        memo = {}
    if amount == 0:
        return 0
    if amount < 0:
        return math.inf
    if amount in memo:
        return memo[amount]
    
    min_coins = math.inf
    for coin in coins:
        res = coin_change_memoization(coins, amount - coin, memo)
        if res != math.inf:
            min_coins = min(min_coins, res + 1)
            
    memo[amount] = min_coins
    return memo[amount]

# --- 2.3 Tabulación (Bottom-Up) ---
# Complejidad: O(m * |coins|) Tiempo | O(m) Memoria
def coin_change_tabulation(coins, amount):
    dp = [math.inf] * (amount + 1)
    dp[0] = 0
    
    for i in range(1, amount + 1):
        for coin in coins:
            if i - coin >= 0:
                dp[i] = min(dp[i], dp[i - coin] + 1)
                
    return dp[amount] if dp[amount] != math.inf else -1