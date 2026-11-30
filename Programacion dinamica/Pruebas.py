from Mochila import knapsack_recursive, knapsack_memoization, knapsack_tabulation
from Cambio import coin_change_recursive, coin_change_memoization, coin_change_tabulation
from Subsecuencia_NoContiguos import lcsq_recursive, lcsq_memoization, lcsq_tabulation
from Subsecuencia_contiguos import lcs_substring_tabulation

import time

def run_tests():
    print("==================================================")
    print("          PRUEBAS DE EVALUACIÓN Y EFICIENCIA      ")
    print("==================================================\n")
    
    # --- PRUEBA 1: MOCHILA ---
    print("--- 1. Problema de la Mochila ---")
    weights = [2, 3, 4, 5, 9, 7, 11, 13, 8, 10, 6, 12, 14, 15]
    values  = [3, 4, 5, 8, 10, 1, 12, 14, 9, 11, 7, 13, 15, 16]
    capacity = 40
    n = len(weights)
    
    # Recursivo
    t0 = time.perf_counter()
    res_rec = knapsack_recursive(weights, values, capacity, n)
    t_rec = time.perf_counter() - t0
    
    # Memoización
    t0 = time.perf_counter()
    res_mem = knapsack_memoization(weights, values, capacity, n)
    t_mem = time.perf_counter() - t0
    
    # Tabulación
    t0 = time.perf_counter()
    res_tab = knapsack_tabulation(weights, values, capacity)
    t_tab = time.perf_counter() - t0
    
    print(f"Resultado (Optimalidad): Rec={res_rec} | Memo={res_mem} | Tab={res_tab}")
    print(f"Tiempo Recursivo:   {t_rec:.6f} s")
    print(f"Tiempo Memoización: {t_mem:.6f} s  (Aceleración: {t_rec/t_mem if t_mem > 0 else 'inf':.1f}x)")
    print(f"Tiempo Tabulación:  {t_tab:.6f} s\n")

    # --- PRUEBA 2: CAMBIO DE MONEDAS ---
    print("--- 2. Cambio de Monedas ---")
    coins = [1, 3, 4, 5]
    amount = 38
    
    t0 = time.perf_counter()
    res_rec = coin_change_recursive(coins, amount)
    t_rec = time.perf_counter() - t0
    
    t0 = time.perf_counter()
    res_mem = coin_change_memoization(coins, amount)
    t_mem = time.perf_counter() - t0
    
    t0 = time.perf_counter()
    res_tab = coin_change_tabulation(coins, amount)
    t_tab = time.perf_counter() - t0
    
    print(f"Resultado (Optimalidad): Rec={res_rec} | Memo={res_mem} | Tab={res_tab}")
    print(f"Tiempo Recursivo:   {t_rec:.6f} s")
    print(f"Tiempo Memoización: {t_mem:.6f} s")
    print(f"Tiempo Tabulación:  {t_tab:.6f} s\n")

    # --- PRUEBA 3: LCSq vs LCS ---
    print("--- 3. LCSq y Subcadena Común Más Larga ---")
    X = "ABCBDAFCGT"
    Y = "BDCABCFTRG"
    
    # LCSq (Subsecuencia)
    t0 = time.perf_counter()
    res_lcsq_rec = lcsq_recursive(X, Y, len(X), len(Y))
    t_rec = time.perf_counter() - t0
    
    res_lcsq_mem = lcsq_memoization(X, Y, len(X), len(Y))
    res_lcsq_tab = lcsq_tabulation(X, Y)
    
    # LCS (Subcadena contigua)
    res_lcs_tab = lcs_substring_tabulation(X, Y)
    
    print(f"LCSq (Subsecuencia): Rec={res_lcsq_rec} | Memo={res_lcsq_mem} | Tab={res_lcsq_tab}")
    print(f"LCS (Subcadena Contigua): Tab={res_lcs_tab}")
    print(f"Tiempo Recursivo LCSq: {t_rec:.6f} s")

if __name__ == "__main__":
    run_tests()