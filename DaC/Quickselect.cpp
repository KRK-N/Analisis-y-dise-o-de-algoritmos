#include <iostream>
#include <vector>
#include <random>
#include <chrono>
#include <algorithm>
#include <cstdint>

template <typename T>
int partition(std::vector<T>& A, int low, int high) {
    T pivot = A[high];
    int i = low - 1;
    for (int j = low; j < high; ++j) {
        if (A[j] <= pivot) {
            i++;
            std::swap(A[i], A[j]);
        }
    }
    std::swap(A[i + 1], A[high]);
    return i + 1;
}

template <typename T>
T quickselect(std::vector<T>& A, int low, int high, int k) {
    if (low <= high) {
        int pivotIndex = partition(A, low, high);

        if (pivotIndex == k) {
            return A[pivotIndex];
        } else if (pivotIndex > k) {
            return quickselect(A, low, pivotIndex - 1, k);
        } else {
            return quickselect(A, pivotIndex + 1, high, k);
        }
    }
    return -1;
}

template <typename T>
void benchmark_quickselect(const std::vector<int>& sizes) {
    std::mt19937 rng(42);
    std::uniform_int_distribution<T> dist(1, 10000000);

    for (int n : sizes) {
        std::vector<T> data(n);
        for (int i = 0; i < n; ++i) {
            data[i] = dist(rng);
        }

        int k = n / 2; // Buscar la mediana (posición n/2)

        auto start = std::chrono::high_resolution_clock::now();
        T val = quickselect(data, 0, n - 1, k);
        auto end = std::chrono::high_resolution_clock::now();

        std::chrono::duration<double, std::milli> duration = end - start;
        std::cout << "N = " << n << "\t | K-th element: " << val 
                  << " | Time: " << duration.count() << " ms" << std::endl;
    }
}

int main() {
    std::vector<int> sizes = {1000, 5000, 10000, 50000, 100000, 500000, 1000000, 5000000, 10000000};
    
    std::cout << "=== QUICKSELECT C++ ===\n" << std::endl;    
    std::cout << "= Testing 32-bit Integers (int32_t) =" << std::endl;
    benchmark_quickselect<int32_t>(sizes);

    std::cout << "\n= Testing 64-bit Integers (int64_t) =" << std::endl;
    benchmark_quickselect<int64_t>(sizes);

    return 0;
}