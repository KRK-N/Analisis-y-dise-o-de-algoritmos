# --- LCS 3.1 Recursividad Ingenua ---
# Complejidad: O(2^(m+n)) Tiempo | O(m + n) Memoria
def lcs_substring_recursive(X, Y, m, n, count=0):
    if m == 0 or n == 0:
        return count
    if X[m - 1] == Y[n - 1]:
        count = lcs_substring_recursive(X, Y, m - 1, n - 1, count + 1)
    return max(count, lcs_substring_recursive(X, Y, m - 1, n, 0), lcs_substring_recursive(X, Y, m, n - 1, 0))

# --- LCS 3.2 Memoización (Top-Down) ---
# Complejidad: O(m * n * max(m,n)) Tiempo | O(m * n * max(m,n)) Memoria
def lcs_substring_memoization(X, Y, m, n, count=0, memo=None):
    if memo is None:
        memo = {}
    if m == 0 or n == 0:
        return count
    if (m, n, count) in memo:
        return memo[(m, n, count)]
    
    current_count = count
    if X[m - 1] == Y[n - 1]:
        current_count = lcs_substring_memoization(X, Y, m - 1, n - 1, count + 1, memo)
        
    res = max(current_count, 
              lcs_substring_memoization(X, Y, m - 1, n, 0, memo), 
              lcs_substring_memoization(X, Y, m, n - 1, 0, memo))
    
    memo[(m, n, count)] = res
    return res

# --- LCS 3.3 Tabulación (Bottom-Up) ---
# Complejidad: O(m * n) Tiempo | O(m * n) Memoria
def lcs_substring_tabulation(X, Y):
    m, n = len(X), len(Y)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    max_length = 0
    
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i - 1] == Y[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
                max_length = max(max_length, dp[i][j])
            else:
                dp[i][j] = 0
                
    return max_length