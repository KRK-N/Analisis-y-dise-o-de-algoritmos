# --- LCSq 3.1 Recursividad Ingenua ---
# Complejidad: O(2^(m+n)) Tiempo | O(m + n) Memoria
def lcsq_recursive(X, Y, m, n):
    if m == 0 or n == 0:
        return 0
    if X[m - 1] == Y[n - 1]:
        return 1 + lcsq_recursive(X, Y, m - 1, n - 1)
    return max(lcsq_recursive(X, Y, m - 1, n), lcsq_recursive(X, Y, m, n - 1))

# --- LCSq 3.2 Memoización (Top-Down) ---
# Complejidad: O(m * n) Tiempo | O(m * n) Memoria
def lcsq_memoization(X, Y, m, n, memo=None):
    if memo is None:
        memo = {}
    if m == 0 or n == 0:
        return 0
    if (m, n) in memo:
        return memo[(m, n)]
    
    if X[m - 1] == Y[n - 1]:
        result = 1 + lcsq_memoization(X, Y, m - 1, n - 1, memo)
    else:
        result = max(lcsq_memoization(X, Y, m - 1, n, memo), lcsq_memoization(X, Y, m, n - 1, memo))
        
    memo[(m, n)] = result
    return result

# --- LCSq 3.3 Tabulación (Bottom-Up) ---
# Complejidad: O(m * n) Tiempo | O(m * n) Memoria
def lcsq_tabulation(X, Y):
    m, n = len(X), len(Y)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                dp[i][j] = 1 + dp[i - 1][j - 1]
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
                
    return dp[m][n]