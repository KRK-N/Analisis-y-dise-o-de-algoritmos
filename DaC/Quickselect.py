import random
import time
import sys

# Elevar el límite de recursión para pruebas de N alto
sys.setrecursionlimit(20000000)

def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

def quickselect(arr, low, high, k):
    while low <= high:
        pivot_index = partition(arr, low, high)
        if pivot_index == k:
            return arr[pivot_index]
        elif pivot_index > k:
            high = pivot_index - 1
        else:
            low = pivot_index + 1
    return None

def run_benchmark():
    sizes = [1000, 5000, 10000, 50000, 100000, 500000, 1000000, 5000000, 10000000]
    random.seed(42)

    print("=== Quickselect Python ===")
    for n in sizes:
        # Generar permutación aleatoria dentro del rango 1 a 10^7
        data = [random.randint(1, 10000000) for _ in range(n)]
        k = n // 2  # Posición k a buscar (1-indexed ajustado a 0-indexed)

        start_time = time.perf_counter()
        result = quickselect(data, 0, n - 1, k)
        end_time = time.perf_counter()

        elapsed_ms = (end_time - start_time) * 1000
        print(f"N = {n:10d} | K-th element: {result:8d} | Time: {elapsed_ms:10.4f} ms")

if __name__ == "__main__":
    run_benchmark()