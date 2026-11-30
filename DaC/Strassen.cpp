#include <iostream>
#include <vector>
#include <chrono>
#include <random>

using namespace std;

// --- Multiplicación Tradicional 2D ---
vector<vector<int>> multiply_standard_2d(const vector<vector<int>>& A, const vector<vector<int>>& B, int n) {
    vector<vector<int>> C(n, vector<int>(n, 0));
    for (int i = 0; i < n; ++i)
        for (int k = 0; k < n; ++k)
            for (int j = 0; j < n; ++j)
                C[i][j] += A[i][k] * B[k][j];
    return C;
}

// --- Multiplicación Tradicional 1D Contiguo ---
vector<int> multiply_standard_1d(const vector<int>& A, const vector<int>& B, int n) {
    vector<int> C(n * n, 0);
    for (int i = 0; i < n; ++i)
        for (int k = 0; k < n; ++k)
            for (int j = 0; j < n; ++j)
                C[i * n + j] += A[i * n + k] * B[k * n + j];
    return C;
}

// Auxiliares para Strassen 1D
vector<int> add_matrix(const vector<int>& A, const vector<int>& B, int size) {
    vector<int> C(size * size);
    for (int i = 0; i < size * size; ++i) C[i] = A[i] + B[i];
    return C;
}

vector<int> sub_matrix(const vector<int>& A, const vector<int>& B, int size) {
    vector<int> C(size * size);
    for (int i = 0; i < size * size; ++i) C[i] = A[i] - B[i];
    return C;
}

// --- Algoritmo de Strassen 1D ---
vector<int> strassen_1d(const vector<int>& A, const vector<int>& B, int n) {
    if (n <= 16) { // Umbral de corte para usar multiplicación estándar
        return multiply_standard_1d(A, B, n);
    }

    int k = n / 2;
    vector<int> A11(k * k), A12(k * k), A21(k * k), A22(k * k);
    vector<int> B11(k * k), B12(k * k), B21(k * k), B22(k * k);

    for (int i = 0; i < k; ++i) {
        for (int j = 0; j < k; ++j) {
            A11[i * k + j] = A[i * n + j];
            A12[i * k + j] = A[i * n + (j + k)];
            A21[i * k + j] = A[(i + k) * n + j];
            A22[i * k + j] = A[(i + k) * n + (j + k)];

            B11[i * k + j] = B[i * n + j];
            B12[i * k + j] = B[i * n + (j + k)];
            B21[i * k + j] = B[(i + k) * n + j];
            B22[i * k + j] = B[(i + k) * n + (j + k)];
        }
    }

    auto P1 = strassen_1d(A11, sub_matrix(B12, B22, k), k);
    auto P2 = strassen_1d(add_matrix(A11, A12, k), B22, k);
    auto P3 = strassen_1d(add_matrix(A21, A22, k), B11, k);
    auto P4 = strassen_1d(A22, sub_matrix(B21, B11, k), k);
    auto P5 = strassen_1d(add_matrix(A11, A22, k), add_matrix(B11, B22, k), k);
    auto P6 = strassen_1d(sub_matrix(A12, A22, k), add_matrix(B21, B22, k), k);
    auto P7 = strassen_1d(sub_matrix(A11, A21, k), add_matrix(B11, B12, k), k);

    auto C11 = add_matrix(sub_matrix(add_matrix(P5, P4, k), P2, k), P6, k);
    auto C12 = add_matrix(P1, P2, k);
    auto C21 = add_matrix(P3, P4, k);
    auto C22 = sub_matrix(sub_matrix(add_matrix(P5, P1, k), P3, k), P7, k);

    vector<int> C(n * n);
    for (int i = 0; i < k; ++i) {
        for (int j = 0; j < k; ++j) {
            C[i * n + j] = C11[i * k + j];
            C[i * n + (j + k)] = C12[i * k + j];
            C[(i + k) * n + j] = C21[i * k + j];
            C[(i + k) * n + (j + k)] = C22[i * k + j];
        }
    }
    return C;
}

int main() {
    vector<int> sizes = {16, 32, 64, 128, 256, 512};
    mt19937 rng(42);
    uniform_int_distribution<int> dist(1, 10);

    cout << "=== STRASSEN c++ ===\n" << endl;
    cout << "N\tTrad 2D (ms)\tTrad 1D (ms)\tStrassen 1D (ms)" << endl;
    cout << "---------------------------------------------------------" << endl;
    for (int n : sizes) {
        vector<int> A1D(n * n), B1D(n * n);
        vector<vector<int>> A2D(n, vector<int>(n)), B2D(n, vector<int>(n));

        for (int i = 0; i < n; ++i) {
            for (int j = 0; j < n; ++j) {
                int val = dist(rng);
                A1D[i * n + j] = A2D[i][j] = val;
                B1D[i * n + j] = B2D[i][j] = val;
            }
        }

        // Benchmark Tradicional 2D
        auto start = chrono::high_resolution_clock::now();
        auto C2D = multiply_standard_2d(A2D, B2D, n);
        auto end = chrono::high_resolution_clock::now();
        double t_trad_2d = chrono::duration<double, milli>(end - start).count();

        // Benchmark Tradicional 1D
        start = chrono::high_resolution_clock::now();
        auto C1D = multiply_standard_1d(A1D, B1D, n);
        end = chrono::high_resolution_clock::now();
        double t_trad_1d = chrono::duration<double, milli>(end - start).count();

        // Benchmark Strassen 1D
        start = chrono::high_resolution_clock::now();
        auto CStrassen = strassen_1d(A1D, B1D, n);
        end = chrono::high_resolution_clock::now();
        double t_strassen = chrono::duration<double, milli>(end - start).count();

        cout << n << "\t" << t_trad_2d << "\t\t" << t_trad_1d << "\t\t" << t_strassen << endl;
    }
    return 0;
}