import time
import random

def trad_1d(A, B, n):
    C = [0] * (n * n)
    for i in range(n):
        for k in range(n):
            a_ik = A[i * n + k]
            for j in range(n):
                C[i * n + j] += a_ik * B[k * n + j]
    return C

def strassen_1d(A, B, n):
    if n <= 16:
        return trad_1d(A, B, n)

    k = n // 2
    size = k * k

    A11, A12, A21, A22 = [0]*size, [0]*size, [0]*size, [0]*size
    B11, B12, B21, B22 = [0]*size, [0]*size, [0]*size, [0]*size

    for i in range(k):
        for j in range(k):
            A11[i*k + j] = A[i*n + j]
            A12[i*k + j] = A[i*n + j + k]
            A21[i*k + j] = A[(i+k)*n + j]
            A22[i*k + j] = A[(i+k)*n + j + k]

            B11[i*k + j] = B[i*n + j]
            B12[i*k + j] = B[i*n + j + k]
            B21[i*k + j] = B[(i+k)*n + j]
            B22[i*k + j] = B[(i+k)*n + j + k]

    add = lambda X, Y: [X[i] + Y[i] for i in range(len(X))]
    sub = lambda X, Y: [X[i] - Y[i] for i in range(len(X))]

    M1 = strassen_1d(A11, sub(B12, B22), k)
    M2 = strassen_1d(add(A11, A12), B22, k)
    M3 = strassen_1d(add(A21, A22), B11, k)
    M4 = strassen_1d(A22, sub(B21, B11), k)
    M5 = strassen_1d(add(A11, A22), add(B11, B22), k)
    M6 = strassen_1d(sub(A12, A22), add(B21, B22), k)
    M7 = strassen_1d(sub(A11, A21), add(B11, B12), k)

    C = [0] * (n * n)
    for i in range(k):
        for j in range(k):
            idx = i * k + j
            C[i*n + j]         = M5[idx] + M4[idx] - M2[idx] + M6[idx]
            C[i*n + j + k]     = M1[idx] + M2[idx]
            C[(i+k)*n + j]     = M3[idx] + M4[idx]
            C[(i+k)*n + j + k] = M5[idx] + M1[idx] - M3[idx] - M7[idx]
    return C

def benchmark():
    sizes = [16, 32, 64, 128, 256, 512]
    random.seed(42)
    print("=== STRASSEN PYTHON ===")
    print(f"{'n':<8}{'Trad 1D (s)':<18}{'Strassen 1D (s)':<18}")
    print("-" * 44)
    for n in sizes:
        A = [random.randint(1, 10) for _ in range(n*n)]
        B = [random.randint(1, 10) for _ in range(n*n)]

        t0 = time.perf_counter()
        trad_1d(A, B, n)
        t_trad = time.perf_counter() - t0

        t0 = time.perf_counter()
        strassen_1d(A, B, n)
        t_strass = time.perf_counter() - t0

        print(f"{n:<8}{t_trad:<18.4f}{t_strass:<18.4f}")

if __name__ == "__main__":
    benchmark()