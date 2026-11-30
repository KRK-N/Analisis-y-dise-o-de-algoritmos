# --- 1.1 Recursividad Ingenua ---
# Complejidad: O(2^n) Tiempo | O(n) Memoria (Pila de llamadas)
def knapsack_recursive(weights, values, capacity, n):
    if n == 0 or capacity == 0:
        return 0
    if weights[n - 1] > capacity:
        return knapsack_recursive(weights, values, capacity, n - 1)
    
    include = values[n - 1] + knapsack_recursive(weights, values, capacity - weights[n - 1], n - 1)
    exclude = knapsack_recursive(weights, values, capacity, n - 1)
    return max(include, exclude)

# --- 1.2 Memoización (Top-Down) ---
# Complejidad: O(n * W) Tiempo | O(n * W) Memoria
def knapsack_memoization(weights, values, capacity, n, memo=None):
    if memo is None:
        memo = {}
    if n == 0 or capacity == 0:
        return 0
    if (n, capacity) in memo:
        return memo[(n, capacity)]
    
    if weights[n - 1] > capacity:
        result = knapsack_memoization(weights, values, capacity, n - 1, memo)
    else:
        include = values[n - 1] + knapsack_memoization(weights, values, capacity - weights[n - 1], n - 1, memo)
        exclude = knapsack_memoization(weights, values, capacity, n - 1, memo)
        result = max(include, exclude)
    
    memo[(n, capacity)] = result
    return result

# --- 1.3 Tabulación (Bottom-Up) ---
# Complejidad: O(n * W) Tiempo | O(n * W) Memoria
def knapsack_tabulation(weights, values, capacity):
    n = len(weights)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    
    for i in range(1, n + 1):
        for w in range(1, capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(values[i - 1] + dp[i - 1][w - weights[i - 1]], dp[i - 1][w])
            else:
                dp[i][w] = dp[i - 1][w]
                
    return dp[n][capacity]